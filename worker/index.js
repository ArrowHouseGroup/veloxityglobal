// Veloxity Global site worker.
// Serves the static site in ./site, and saves form submissions to the D1 database bound as DB.
//
// veloxityglobal.com  301 redirect to www.veloxityglobal.com
// POST /api/submit   any site form (research sign-up, contact, research idea, research brief)
// Everything else    static files from ./site

const SCHEMA = `CREATE TABLE IF NOT EXISTS submissions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  form TEXT NOT NULL,
  name TEXT,
  email TEXT,
  organization TEXT,
  report TEXT,
  details TEXT,
  country TEXT
)`;

const FORMS = new Set(["research-access", "Work with us", "Research idea", "Bespoke research brief"]);
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

let schemaReady = false;

function clip(v, n = 2000) {
  return typeof v === "string" ? v.trim().slice(0, n) : null;
}

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store" },
  });
}

// Form fields use different capitalisation on different forms ("email" vs "Email").
function pick(fields, ...names) {
  for (const n of names) {
    if (fields[n]) return fields[n];
  }
  return null;
}

async function handleSubmit(request, env) {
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

  if (!schemaReady) {
    await env.DB.prepare(SCHEMA).run();
    schemaReady = true;
  }

  await env.DB.prepare(
    "INSERT INTO submissions (form, name, email, organization, report, details, country) VALUES (?, ?, ?, ?, ?, ?, ?)"
  )
    .bind(
      formName,
      clip(pick(fields, "name", "Name"), 200),
      email,
      clip(pick(fields, "organization", "Organization"), 200),
      clip(fields["report"], 200),
      Object.keys(details).length ? JSON.stringify(details) : null,
      (request.cf && request.cf.country) || null
    )
    .run();

  return json({ ok: true });
}

export default {
  async fetch(request, env) {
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
        return await handleSubmit(request, env);
      } catch (err) {
        console.error("submit failed", err);
        return json({ ok: false, error: "could not save" }, 500);
      }
    }

    return env.ASSETS.fetch(request);
  },
};
