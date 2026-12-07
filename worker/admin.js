// Private dashboard at /admin: research sign-ups, report downloads and form messages.
// Protected by the ADMIN_PASSWORD secret (Cloudflare → Worker → Settings → Variables and Secrets).

import { REPORT_TITLES } from "./report-titles.js";

const COOKIE = "vg_admin";
const SESSION_DAYS = 7;
const TZ = "America/New_York";
const BAR = "#7d6a88"; // the site's purple, deepened for 3:1 contrast on white

// ---------------------------------------------------------------- helpers
export function esc(v) {
  return String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

const enc = new TextEncoder();

async function hmac(key, msg) {
  const k = await crypto.subtle.importKey("raw", enc.encode("vg-admin:" + key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, enc.encode(msg));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function sameString(a, b) {
  if (a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

function getCookie(request, name) {
  const m = (request.headers.get("cookie") || "").match(new RegExp("(?:^|;\\s*)" + name + "=([^;]+)"));
  return m ? decodeURIComponent(m[1]) : null;
}

async function isSignedIn(request, env) {
  const c = getCookie(request, COOKIE);
  if (!c || !env.ADMIN_PASSWORD) return false;
  const [exp, sig] = c.split(".");
  if (!exp || !sig || Number(exp) < Date.now()) return false;
  return sameString(sig, await hmac(env.ADMIN_PASSWORD, exp));
}

const SECURITY = {
  "cache-control": "no-store",
  "x-robots-tag": "noindex, nofollow",
  "x-frame-options": "DENY",
  "referrer-policy": "no-referrer",
  "content-security-policy":
    "default-src 'none'; style-src 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src data:; form-action 'self'; base-uri 'none'; frame-ancestors 'none'",
};

function page(html, status = 200, extra = {}) {
  return new Response(html, { status, headers: { "content-type": "text/html; charset=utf-8", ...SECURITY, ...extra } });
}

function when(utc) {
  // D1 stores "YYYY-MM-DD HH:MM:SS" in UTC
  const d = new Date(String(utc).replace(" ", "T") + "Z");
  return isNaN(d) ? esc(utc) : d.toLocaleString("en-US", { timeZone: TZ, month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
}

function nyDay(d) {
  return d.toLocaleDateString("en-CA", { timeZone: TZ }); // YYYY-MM-DD
}

function title(slug) {
  return REPORT_TITLES[slug] || slug || "—";
}

function details(json) {
  try { return JSON.parse(json || "{}"); } catch { return {}; }
}

// ---------------------------------------------------------------- layout
const CSS = `
*{box-sizing:border-box;min-width:0}
body{margin:0;background:#f4f3f4;color:#000;font:15px/1.5 Archivo,"Helvetica Neue",Arial,sans-serif}
a{color:inherit}
header{background:#000;color:#fff;padding:0 max(4vw,16px)}
header .in{max-width:1240px;margin:0 auto;display:flex;align-items:center;gap:16px;min-height:60px;flex-wrap:wrap}
.logo{font-stretch:125%;font-weight:900;letter-spacing:.04em;display:flex;align-items:center;gap:9px;text-decoration:none}
.logo i{width:20px;height:9px;background:#a38fae;transform:skewX(-24deg);display:block}
header nav{margin-left:auto;display:flex;gap:6px;flex-wrap:wrap}
header nav a,header nav button{color:#b4afb7;text-decoration:none;font:inherit;background:none;border:0;padding:8px 10px;cursor:pointer}
header nav a:hover,header nav button:hover{color:#fff}
main{max-width:1240px;margin:0 auto;padding:28px max(4vw,16px) 64px}
h1{font-stretch:125%;font-weight:800;font-size:clamp(26px,3vw,36px);letter-spacing:-.02em;line-height:1.1;margin:0 0 4px}
h2{font-stretch:112%;font-weight:700;font-size:19px;margin:0 0 14px}
.sub{color:#5c5751;margin:0 0 24px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(11em,1fr));gap:12px;margin-bottom:12px}
.kpi{background:#fff;border:1px solid #e2e0e3;padding:16px 18px}
.kpi b{display:block;font-stretch:125%;font-weight:800;font-size:34px;line-height:1.1;font-variant-numeric:tabular-nums}
.kpi span{color:#5c5751;font-size:14px}
.grid{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:12px;margin-bottom:12px}
@media(max-width:860px){.grid{grid-template-columns:minmax(0,1fr)}}
.card{background:#fff;border:1px solid #e2e0e3;padding:20px}
.card+.card{margin-top:12px}
.grid>.card{margin-top:0}
.days{display:flex;align-items:flex-end;gap:2px;height:170px;border-bottom:1px solid #000;padding-top:22px}
.day{flex:1;position:relative;height:100%;display:flex;align-items:flex-end}
.day i{display:block;width:100%;background:${BAR};border-radius:4px 4px 0 0;min-height:0}
.day.zero i{background:none}
.day em{display:none;position:absolute;bottom:calc(100% + 4px);left:50%;transform:translateX(-50%);background:#000;color:#fff;font:600 12px Archivo,Arial,sans-serif;font-style:normal;padding:4px 8px;white-space:nowrap;z-index:2}
.day:hover em{display:block}
.day:hover i{background:#000}
.axis{display:flex;justify-content:space-between;color:#5c5751;font-size:13px;margin-top:6px}
.rows{display:grid;gap:8px}
.r{display:grid;grid-template-columns:minmax(8em,13em) minmax(0,1fr) auto;gap:10px;align-items:center;font-size:14px}
.r .t{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.r .b{height:14px;background:#efedf0}
.r .b i{display:block;height:100%;background:${BAR};border-radius:0 4px 4px 0}
.r .v{font-variant-numeric:tabular-nums;white-space:nowrap;color:#5c5751}
.r .v b{color:#000}
@media(max-width:600px){.r{grid-template-columns:minmax(0,1fr) auto;row-gap:4px}.r .t{grid-column:1/-1}}
.empty{color:#5c5751;padding:18px 0}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:14px}
th{text-align:left;font-weight:600;color:#5c5751;border-bottom:2px solid #000;padding:8px 10px 8px 0;white-space:nowrap}
td{border-bottom:1px solid #e2e0e3;padding:9px 10px 9px 0;vertical-align:top}
td.n{white-space:nowrap;color:#5c5751}
.tag{display:inline-block;background:#efedf0;padding:1px 7px;margin:0 4px 4px 0;font-size:13px;white-space:nowrap}
.head{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.head h2{margin:0}
.btn{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1.5px solid #000;text-decoration:none;font-weight:600;font-size:14px;background:#fff}
.btn:hover{background:#000;color:#fff}
.msg{white-space:pre-wrap;max-width:60ch}
form.login{max-width:380px;margin:12vh auto;background:#fff;border:1px solid #e2e0e3;padding:28px;display:grid;gap:14px}
label{display:grid;gap:6px;font-weight:600}
input{font:16px Archivo,Arial,sans-serif;padding:12px;border:1.5px solid #000;border-radius:0}
button.go{font:600 15px Archivo,Arial,sans-serif;min-height:46px;background:#000;color:#fff;border:0;cursor:pointer}
.err{color:#a1132a;font-weight:600;margin:0}
:focus-visible{outline:2px solid #7d6a88;outline-offset:2px}
`;

function shell(body, signedIn) {
  const nav = signedIn
    ? `<nav><a href="#signups">Sign-ups</a><a href="#downloads">Downloads</a><a href="#messages">Messages</a><a href="/" target="_blank" rel="noopener">View site</a><form method="post" action="/admin/logout" style="margin:0"><button type="submit">Sign out</button></form></nav>`
    : "";
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Veloxity Admin</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap">
<style>${CSS}</style></head><body><header><div class="in"><a class="logo" href="/admin"><i></i>VELOXITY</a><span style="color:#b4afb7">Admin</span>${nav}</div></header>${body}</body></html>`;
}

// ---------------------------------------------------------------- pages
function loginPage(error, configured) {
  if (!configured) {
    return shell(`<main><form class="login"><h1>Dashboard not set up</h1>
<p>Add a secret named <b>ADMIN_PASSWORD</b> to the veloxityglobal Worker in Cloudflare (Settings → Variables and Secrets), then reload this page.</p></form></main>`, false);
  }
  return shell(`<main><form class="login" method="post" action="/admin/login">
<h1>Sign in</h1><p class="sub" style="margin:0">Veloxity Global dashboard</p>
${error ? `<p class="err">That password didn't match. Try again.</p>` : ""}
<label for="pw">Password<input id="pw" name="password" type="password" autocomplete="current-password" required autofocus></label>
<button class="go" type="submit">Sign in</button></form></main>`, false);
}

async function dashboard(env) {
  const db = env.DB;
  const one = async (sql) => (await db.prepare(sql).first()) || {};
  const all = async (sql) => (await db.prepare(sql).all()).results || [];

  const k = await one(`SELECT
      (SELECT count(*) FROM submissions WHERE form='research-access') AS signups,
      (SELECT count(*) FROM submissions WHERE form='research-access' AND created_at >= datetime('now','-7 days')) AS week,
      (SELECT count(*) FROM downloads) AS downloads,
      (SELECT count(DISTINCT submission_id) FROM downloads WHERE submission_id IS NOT NULL) AS readers,
      (SELECT count(*) FROM submissions WHERE form<>'research-access') AS messages`);

  // sign-ups per day, last 30 days, bucketed in New York time
  const recent = await all(`SELECT created_at FROM submissions WHERE form='research-access' AND created_at >= datetime('now','-31 days')`);
  const counts = {};
  for (const r of recent) {
    const d = nyDay(new Date(String(r.created_at).replace(" ", "T") + "Z"));
    counts[d] = (counts[d] || 0) + 1;
  }
  const days = [];
  for (let i = 29; i >= 0; i--) days.push(nyDay(new Date(Date.now() - i * 86400000)));
  const max = Math.max(1, ...days.map((d) => counts[d] || 0));
  const label = (d) => new Date(d + "T12:00:00Z").toLocaleDateString("en-US", { month: "short", day: "numeric", timeZone: "UTC" });
  const bars = days.map((d) => {
    const c = counts[d] || 0;
    return `<div class="day${c ? "" : " zero"}"><i style="height:${((c / max) * 100).toFixed(1)}%"></i><em>${label(d)}: ${c} sign-up${c === 1 ? "" : "s"}</em></div>`;
  }).join("");

  // by report: sign-ups (which report unlocked it) and downloads
  const byReport = {};
  for (const r of await all(`SELECT report, count(*) AS c FROM submissions WHERE form='research-access' GROUP BY report`))
    (byReport[r.report] ||= { s: 0, d: 0 }).s = r.c;
  for (const r of await all(`SELECT report, count(*) AS c FROM downloads GROUP BY report`))
    (byReport[r.report] ||= { s: 0, d: 0 }).d = r.c;
  const reportRows = Object.entries(byReport).sort((a, b) => b[1].d - a[1].d || b[1].s - a[1].s);
  const maxD = Math.max(1, ...reportRows.map(([, v]) => v.d));
  const reportsHtml = reportRows.length
    ? `<div class="rows">${reportRows.map(([slug, v]) => `<div class="r"><span class="t" title="${esc(title(slug))}">${esc(title(slug))}</span><span class="b"><i style="width:${((v.d / maxD) * 100).toFixed(1)}%"></i></span><span class="v"><b>${v.d}</b> download${v.d === 1 ? "" : "s"} · ${v.s} sign-up${v.s === 1 ? "" : "s"}</span></div>`).join("")}</div>`
    : `<p class="empty">No downloads yet.</p>`;

  // sign-ups with what each person downloaded
  const people = await all(`SELECT s.id, s.created_at, s.name, s.email, s.organization, s.report, s.details, s.country,
      (SELECT group_concat(report, '|') FROM (SELECT DISTINCT report FROM downloads d WHERE d.submission_id = s.id)) AS dl
    FROM submissions s WHERE s.form='research-access' ORDER BY s.id DESC LIMIT 250`);
  const peopleHtml = people.length
    ? `<div class="scroll"><table><thead><tr><th>When</th><th>Name</th><th>Email</th><th>Organization</th><th>Role</th><th>Signed up on</th><th>Downloaded</th><th>Country</th></tr></thead><tbody>${people.map((p) => {
        const dl = (p.dl || "").split("|").filter(Boolean);
        return `<tr><td class="n">${when(p.created_at)}</td><td>${esc(p.name)}</td><td><a href="mailto:${esc(p.email)}">${esc(p.email)}</a></td><td>${esc(p.organization)}</td><td>${esc(details(p.details).role)}</td><td>${esc(title(p.report))}</td><td>${dl.length ? dl.map((s) => `<span class="tag">${esc(title(s))}</span>`).join("") : '<span style="color:#5c5751">None yet</span>'}</td><td class="n">${esc(p.country)}</td></tr>`;
      }).join("")}</tbody></table></div>`
    : `<p class="empty">No sign-ups yet. They'll appear here as soon as someone registers on a research page.</p>`;

  // latest downloads
  const dls = await all(`SELECT d.created_at, d.report, d.country, s.name, s.email FROM downloads d LEFT JOIN submissions s ON s.id = d.submission_id ORDER BY d.id DESC LIMIT 100`);
  const dlHtml = dls.length
    ? `<div class="scroll"><table><thead><tr><th>When</th><th>Report</th><th>Who</th><th>Country</th></tr></thead><tbody>${dls.map((d) => `<tr><td class="n">${when(d.created_at)}</td><td>${esc(title(d.report))}</td><td>${d.email ? `${esc(d.name)} · ${esc(d.email)}` : '<span style="color:#5c5751">Not identified</span>'}</td><td class="n">${esc(d.country)}</td></tr>`).join("")}</tbody></table></div>`
    : `<p class="empty">No downloads yet.</p>`;

  // other forms
  const msgs = await all(`SELECT created_at, form, name, email, organization, details FROM submissions WHERE form<>'research-access' ORDER BY id DESC LIMIT 100`);
  const msgHtml = msgs.length
    ? `<div class="scroll"><table><thead><tr><th>When</th><th>Form</th><th>From</th><th>Organization</th><th>Details</th></tr></thead><tbody>${msgs.map((m) => {
        const d = details(m.details);
        const lines = Object.entries(d).map(([k2, v]) => `<b>${esc(k2)}:</b> ${esc(v)}`).join("<br>");
        return `<tr><td class="n">${when(m.created_at)}</td><td>${esc(m.form)}</td><td>${esc(m.name)}<br><a href="mailto:${esc(m.email)}">${esc(m.email)}</a></td><td>${esc(m.organization)}</td><td class="msg">${lines}</td></tr>`;
      }).join("")}</tbody></table></div>`
    : `<p class="empty">No messages yet.</p>`;

  const body = `<main>
<h1>Research dashboard</h1><p class="sub">Times in New York time. Updated every time you load the page.</p>
<div class="kpis">
  <div class="kpi"><b>${k.signups || 0}</b><span>research sign-ups</span></div>
  <div class="kpi"><b>${k.week || 0}</b><span>sign-ups in the last 7 days</span></div>
  <div class="kpi"><b>${k.downloads || 0}</b><span>white paper downloads</span></div>
  <div class="kpi"><b>${k.readers || 0}</b><span>people who downloaded</span></div>
  <div class="kpi"><b>${k.messages || 0}</b><span>contact and brief messages</span></div>
</div>
<div class="grid">
  <section class="card"><h2>Sign-ups per day, last 30 days</h2><div class="days" role="img" aria-label="Research sign-ups per day over the last 30 days">${bars}</div>
    <div class="axis"><span>${label(days[0])}</span><span>${label(days[15])}</span><span>Today</span></div></section>
  <section class="card" id="downloads"><h2>Reports by downloads</h2>${reportsHtml}</section>
</div>
<section class="card" id="signups"><div class="head"><h2>Who signed up, and what they downloaded</h2><a class="btn" href="/admin/export/signups.csv">Download as spreadsheet</a></div>${peopleHtml}</section>
<section class="card"><div class="head"><h2>Latest downloads</h2><a class="btn" href="/admin/export/downloads.csv">Download as spreadsheet</a></div>${dlHtml}</section>
<section class="card" id="messages"><div class="head"><h2>Messages from the other forms</h2><a class="btn" href="/admin/export/messages.csv">Download as spreadsheet</a></div>${msgHtml}</section>
</main>`;
  return shell(body, true);
}

// ---------------------------------------------------------------- CSV
function csvCell(v) {
  let s = String(v ?? "");
  if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; // stop spreadsheet formulas
  return '"' + s.replace(/"/g, '""') + '"';
}

async function csv(env, kind) {
  const db = env.DB;
  let head, rows;
  if (kind === "signups") {
    head = ["created_at_utc", "name", "email", "organization", "role", "signed_up_on", "downloaded", "country"];
    const r = (await db.prepare(`SELECT s.created_at, s.name, s.email, s.organization, s.details, s.report, s.country,
        (SELECT group_concat(report, '|') FROM (SELECT DISTINCT report FROM downloads d WHERE d.submission_id = s.id)) AS dl
      FROM submissions s WHERE form='research-access' ORDER BY s.id DESC`).all()).results;
    rows = r.map((x) => [x.created_at, x.name, x.email, x.organization, details(x.details).role, title(x.report),
      (x.dl || "").split("|").filter(Boolean).map(title).join("; "), x.country]);
  } else if (kind === "downloads") {
    head = ["created_at_utc", "report", "name", "email", "country"];
    const r = (await db.prepare(`SELECT d.created_at, d.report, s.name, s.email, d.country FROM downloads d LEFT JOIN submissions s ON s.id = d.submission_id ORDER BY d.id DESC`).all()).results;
    rows = r.map((x) => [x.created_at, title(x.report), x.name, x.email, x.country]);
  } else if (kind === "messages") {
    head = ["created_at_utc", "form", "name", "email", "organization", "details"];
    const r = (await db.prepare(`SELECT created_at, form, name, email, organization, details FROM submissions WHERE form<>'research-access' ORDER BY id DESC`).all()).results;
    rows = r.map((x) => [x.created_at, x.form, x.name, x.email, x.organization,
      Object.entries(details(x.details)).map(([k, v]) => `${k}: ${v}`).join(" | ")]);
  } else {
    return null;
  }
  const body = "﻿" + [head, ...rows].map((r) => r.map(csvCell).join(",")).join("\r\n");
  return new Response(body, {
    headers: { ...SECURITY, "content-type": "text/csv; charset=utf-8", "content-disposition": `attachment; filename="veloxity-${kind}-${nyDay(new Date())}.csv"` },
  });
}

// ---------------------------------------------------------------- router
export async function handleAdmin(request, env, url, ensureSchema) {
  const path = url.pathname.replace(/\/+$/, "") || "/admin";
  const configured = Boolean(env.ADMIN_PASSWORD);

  if (path === "/admin/login" && request.method === "POST") {
    if (!configured) return page(loginPage(false, false), 503);
    const form = await request.formData().catch(() => null);
    const pw = form && typeof form.get("password") === "string" ? form.get("password") : "";
    // Ignore stray spaces or line breaks at either end (easy to paste by accident).
    const ok = sameString(await hmac(env.ADMIN_PASSWORD, "pw:" + pw.trim()), await hmac(env.ADMIN_PASSWORD, "pw:" + String(env.ADMIN_PASSWORD).trim()));
    if (!ok) {
      await new Promise((r) => setTimeout(r, 600)); // slow down guessing
      return page(loginPage(true, true), 401);
    }
    const exp = String(Date.now() + SESSION_DAYS * 86400000);
    const value = exp + "." + (await hmac(env.ADMIN_PASSWORD, exp));
    return new Response(null, {
      status: 303,
      headers: { ...SECURITY, location: "/admin", "set-cookie": `${COOKIE}=${value}; Path=/admin; Max-Age=${SESSION_DAYS * 86400}; HttpOnly; Secure; SameSite=Strict` },
    });
  }

  if (path === "/admin/logout" && request.method === "POST") {
    return new Response(null, { status: 303, headers: { ...SECURITY, location: "/admin", "set-cookie": `${COOKIE}=; Path=/admin; Max-Age=0; HttpOnly; Secure; SameSite=Strict` } });
  }

  if (!(await isSignedIn(request, env))) return page(loginPage(false, configured), configured ? 200 : 503);
  if (!env.DB) return page(shell(`<main><h1>Database not connected</h1></main>`, true), 503);
  await ensureSchema(env);

  if (path === "/admin") return page(await dashboard(env));
  const m = path.match(/^\/admin\/export\/(signups|downloads|messages)\.csv$/);
  if (m && request.method === "GET") return csv(env, m[1]);
  return page(shell(`<main><h1>Not found</h1><p><a href="/admin">Back to the dashboard</a></p></main>`, true), 404);
}
