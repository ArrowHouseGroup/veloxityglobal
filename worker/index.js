// Veloxity Global site worker.
// Serves the static site in ./site, saves form submissions and report downloads to the
// D1 database bound as DB, and runs the private dashboard at /admin.
//
// veloxityglobal.com    301 redirect to www.veloxityglobal.com
// POST /api/submit      any site form (research sign-up, contact, research idea, research brief)
// GET /reports/*.pdf    the white paper, with the download recorded
// /admin                private dashboard (see admin.js)
// Everything else       static files from ./site

import { handleAdmin } from "./admin.js";
import { notifySubmission } from "./notify.js";

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS submissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    form TEXT NOT NULL,
    name TEXT,
    email TEXT,
    organization TEXT,
    report TEXT,
    details TEXT,
    country TEXT
  )`,
  `CREATE TABLE IF NOT EXISTS downloads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    report TEXT NOT NULL,
    submission_id INTEGER,
    country TEXT
  )`,
  `CREATE INDEX IF NOT EXISTS downloads_submission ON downloads (submission_id)`,
];
// Added after launch; ALTER fails harmlessly once the column exists.
const MIGRATIONS = [`ALTER TABLE submissions ADD COLUMN reader_token TEXT`];

const FORMS = new Set(["research-access", "Work with us", "Research idea", "Bespoke research brief"]);
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const READER_COOKIE = "vg_reader";

let schemaReady = false;

async function ensureSchema(env) {
  if (schemaReady) return;
  for (const sql of SCHEMA) await env.DB.prepare(sql).run();
  for (const sql of MIGRATIONS) {
    try { await env.DB.prepare(sql).run(); } catch { /* already applied */ }
  }
  await env.DB.prepare(`CREATE INDEX IF NOT EXISTS submissions_reader ON submissions (reader_token)`).run();
  schemaReady = true;
}

function clip(v, n = 2000) {
  return typeof v === "string" ? v.trim().slice(0, n) : null;
}

function json(body, status = 200, headers = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store", ...headers },
  });
}

function getCookie(request, name) {
  const m = (request.headers.get("cookie") || "").match(new RegExp("(?:^|;\\s*)" + name + "=([^;]+)"));
  return m ? decodeURIComponent(m[1]) : null;
}

// Form fields use different capitalisation on different forms ("email" vs "Email").
function pick(fields, ...names) {
  for (const n of names) {
    if (fields[n]) return fields[n];
  }
  return null;
}

async function handleSubmit(request, env, ctx) {
  if (!env.DB) return json({ ok: false, error: "storage not configured" }, 503);

  let form;
  try {
    form = await request.formData();
  } catch {
    return json({ ok: false, error: "bad form data" }, 400);
  }

  const fields = {};
  for (const [k, v] of form.entries()) {
    if (typeof v === "string") fields[k] = clip(v);
  }

  // Spam trap: real visitors never see or fill this field.
  if (fields["bot-field"]) return json({ ok: true });

  const formName = fields["form-name"];
  if (!FORMS.has(formName)) return json({ ok: false, error: "unknown form" }, 400);

  const email = clip(pick(fields, "email", "Email"), 320);
  if (!email || !EMAIL_RE.test(email)) return json({ ok: false, error: "valid email required" }, 400);

  const known = new Set(["form-name", "bot-field", "name", "Name", "email", "Email", "organization", "Organization", "report"]);
  const details = {};
  for (const [k, v] of Object.entries(fields)) {
    if (!known.has(k) && v) details[k] = v;
  }

  await ensureSchema(env);

  // A research sign-up gets a random reader id in a cookie, so later downloads
  // from the same browser are linked to this sign-up. No email goes in the cookie or URL.
  const token = formName === "research-access" ? crypto.randomUUID() : null;

  await env.DB.prepare(
    "INSERT INTO submissions (form, name, email, organization, report, details, country, reader_token) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
  )
    .bind(
      formName,
      clip(pick(fields, "name", "Name"), 200),
      email,
      clip(pick(fields, "organization", "Organization"), 200),
      clip(fields["report"], 200),
      Object.keys(details).length ? JSON.stringify(details) : null,
      (request.cf && request.cf.country) || null,
      token
    )
    .run();

  // Email a copy of the submission (only if RESEND_API_KEY is set). Runs after the
  // response is sent, so a slow or failed email never blocks the visitor.
  const note = {
    form: formName,
    name: pick(fields, "name", "Name"),
    email,
    organization: pick(fields, "organization", "Organization"),
    report: fields["report"],
    details,
    country: (request.cf && request.cf.country) || null,
  };
  if (ctx) ctx.waitUntil(notifySubmission(env, note).catch((err) => console.error("notify failed", err)));

  const headers = token
    ? { "set-cookie": `${READER_COOKIE}=${token}; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax` }
    : {};
  return json({ ok: true }, 200, headers);
}

async function recordDownload(request, env, slug) {
  await ensureSchema(env);
  const token = getCookie(request, READER_COOKIE);
  let submissionId = null;
  if (token && /^[0-9a-f-]{36}$/i.test(token)) {
    const row = await env.DB.prepare("SELECT id FROM submissions WHERE reader_token = ? ORDER BY id DESC LIMIT 1").bind(token).first();
    submissionId = row ? row.id : null;
  }
  await env.DB.prepare("INSERT INTO downloads (report, submission_id, country) VALUES (?, ?, ?)")
    .bind(slug, submissionId, (request.cf && request.cf.country) || null)
    .run();
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    // The site lives at www. Send the bare domain there, keeping the path.
    if (url.hostname === "veloxityglobal.com") {
      url.hostname = "www.veloxityglobal.com";
      url.protocol = "https:";
      return Response.redirect(url.toString(), 301);
    }

    if (url.pathname === "/api/submit") {
      if (request.method !== "POST") return json({ ok: false, error: "use POST" }, 405);
      try {
        return await handleSubmit(request, env, ctx);
      } catch (err) {
        console.error("submit failed", err);
        return json({ ok: false, error: "could not save" }, 500);
      }
    }

    // Health check for the dashboard setup. Says only whether things are configured.
    if (url.pathname === "/api/status" || url.pathname === "/dashboard-status") {
      let db = false;
      let counts = null;
      try { if (env.DB) { await env.DB.prepare("SELECT 1").first(); db = true; await ensureSchema(env);
        counts = await env.DB.prepare("SELECT (SELECT count(*) FROM submissions WHERE form='research-access') AS research_signups, (SELECT count(*) FROM submissions WHERE form<>'research-access') AS form_messages, (SELECT count(*) FROM downloads) AS downloads, (SELECT max(created_at) FROM submissions) AS last_submission_utc").first(); } } catch (err) { console.error("status failed", err); }
      return json({ ok: true, dashboard_password_set: Boolean(env.ADMIN_PASSWORD && String(env.ADMIN_PASSWORD).trim()), email_alerts_on: Boolean(env.RESEND_API_KEY), database_connected: db, counts }, 200);
    }

    if (url.pathname === "/admin" || url.pathname.startsWith("/admin/")) {
      try {
        return await handleAdmin(request, env, url, ensureSchema);
      } catch (err) {
        console.error("admin failed", err);
        return new Response("Something went wrong loading the dashboard.", { status: 500, headers: { "cache-control": "no-store" } });
      }
    }

    const response = await env.ASSETS.fetch(request);

    // Count a white paper download once per open: PDF viewers often fetch the
    // file in pieces, so only the request for the start of the file counts.
    const pdf = url.pathname.match(/^\/reports\/([a-z0-9-]+)\.pdf$/);
    const range = request.headers.get("range");
    if (pdf && request.method === "GET" && response.ok && env.DB && (!range || /^bytes=0-/.test(range))) {
      ctx.waitUntil(recordDownload(request, env, pdf[1]).catch((err) => console.error("download log failed", err)));
    }

    return response;
  },
};
