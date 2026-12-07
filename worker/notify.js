// Emails a copy of every form submission, sent through Resend (resend.com).
// Turned on by adding a RESEND_API_KEY secret to the Worker in Cloudflare.
// Optional variables: NOTIFY_TO (default below) and NOTIFY_FROM.

import { REPORT_TITLES } from "./report-titles.js";

const DEFAULT_TO = "enter@arrowhousegroup.com";
// Resend's shared test sender works without verifying a domain, but only
// delivers to the email address the Resend account was created with.
const DEFAULT_FROM = "Veloxity Global website <onboarding@resend.dev>";

const LABELS = {
  "research-access": "Research sign-up",
  "Work with us": "Work with us enquiry",
  "Research idea": "Research idea",
  "Bespoke research brief": "Bespoke research brief",
};

function esc(v) {
  return String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

// Keep header-bound text on one line.
function line(v, max = 150) {
  return String(v ?? "").replace(/[\r\n]+/g, " ").trim().slice(0, max);
}

export async function notifySubmission(env, s) {
  if (!env.RESEND_API_KEY) return;
  const kind = LABELS[s.form] || s.form;
  const report = s.report ? REPORT_TITLES[s.report] || s.report : null;

  const rows = [
    ["Form", kind],
    ["Name", s.name],
    ["Email", s.email],
    ["Organization", s.organization],
    ["White paper", report],
    ...Object.entries(s.details || {}).map(([k, v]) => [k.charAt(0).toUpperCase() + k.slice(1), v]),
    ["Country", s.country],
  ].filter(([, v]) => v);

  const subject = line(`New ${kind.toLowerCase()}: ${s.name || s.email}${report ? " · " + report : ""}`);
  const html = `<div style="font:15px/1.5 Arial,sans-serif;color:#000">
<p style="margin:0 0 14px"><b>New ${esc(kind.toLowerCase())}</b> on veloxityglobal.com</p>
<table style="border-collapse:collapse">${rows
    .map(([k, v]) => `<tr><td style="padding:6px 16px 6px 0;color:#5c5751;vertical-align:top;white-space:nowrap">${esc(k)}</td><td style="padding:6px 0;white-space:pre-wrap">${esc(v)}</td></tr>`)
    .join("")}</table>
<p style="margin:18px 0 0;color:#5c5751;font-size:13px">Reply to this email to answer them directly. See everyone at <a href="https://www.veloxityglobal.com/admin">www.veloxityglobal.com/admin</a>.</p></div>`;
  const text = rows.map(([k, v]) => `${k}: ${v}`).join("\n") + "\n\nDashboard: https://www.veloxityglobal.com/admin";

  const body = {
    from: env.NOTIFY_FROM || DEFAULT_FROM,
    to: String(env.NOTIFY_TO || DEFAULT_TO).split(",").map((x) => x.trim()).filter(Boolean),
    subject,
    html,
    text,
  };
  if (s.email) body.reply_to = line(s.email, 320);

  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, "content-type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!r.ok) console.error("notify failed", r.status, await r.text());
}
