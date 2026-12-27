// NRI Foundation CRM agent (Form145Form146.com). Supabase edge function "nrif-lead-notify".
//
// 1. {id}            Called by the nrif_leads insert trigger. Assigns an owner, emails the owner (cc info@)
//                    and sends the client a fixed acknowledgement + document checklist. Only acts on a lead
//                    that is under 15 minutes old and not yet handled, so the public URL can't be used to spam.
// 2. {job:"tick",key} Called by pg_cron every 15 minutes. Sends owner reminders and escalations, client
//                    document reminders (day 2, 5, 10), the 9 AM IST team digest and the Monday report.
//                    key must match nrif_agent_config.agent_key.
// Every message is logged in nrif_lead_events. Templates are fixed text: no prices beyond the published fee,
// no tax advice, no "largest/lowest" claims.
import { createClient } from "npm:@supabase/supabase-js@2.45.4";
import nodemailer from "npm:nodemailer@6.9.14";

const INFO = Deno.env.get("NRIF_NOTIFY_TO") ?? "info@form145form146.com";
const USER = Deno.env.get("ZOHO_SMTP_USER") ?? "info@form145form146.com";
const PASS = Deno.env.get("ZOHO_SMTP_PASSWORD") ?? "";
const SITE = "https://form145form146.com";
const CRM = SITE + "/crm/";
const WA = "https://wa.me/919937160591?text=" + encodeURIComponent("[Form145Form146] Sending my documents");
const PHONE = "+91 99371 60591";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const mailer = nodemailer.createTransport({ host: "smtp.zoho.in", port: 465, secure: true, auth: { user: USER, pass: PASS } });

const esc = (s: unknown) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]!));
const first = (n: string) => (n || "").trim().split(/\s+/)[0] || "there";
const ist = (d: Date | string) => new Date(d).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" });
const istParts = () => {
  const p = Object.fromEntries(new Intl.DateTimeFormat("en-GB", { timeZone: "Asia/Kolkata", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", weekday: "short", hour12: false }).formatToParts(new Date()).map((x) => [x.type, x.value]));
  return { date: `${p.year}-${p.month}-${p.day}`, hour: Number(p.hour) % 24, weekday: p.weekday as string };
};
const workingNow = () => { const t = istParts(); return t.weekday !== "Sun" && t.hour >= 9 && t.hour < 20; };
const looksLikeEmail = (e: unknown) => typeof e === "string" && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e.trim());

async function log(lead_id: string | null, kind: string, detail: Record<string, unknown> = {}) {
  await db.from("nrif_lead_events").insert({ lead_id, kind, detail });
}
async function send(o: { to: string | string[]; cc?: string | string[]; subject: string; text: string; html: string; replyTo?: string; fromName?: string }) {
  if (!PASS) throw new Error("ZOHO_SMTP_PASSWORD not set");
  await mailer.sendMail({ from: `"${o.fromName ?? "The NRI Foundation"}" <${USER}>`, to: o.to, cc: o.cc, replyTo: o.replyTo ?? INFO, subject: o.subject, text: o.text, html: o.html });
}
const para = (lines: string[]) => lines.map((l) => `<p style="margin:0 0 12px">${l}</p>`).join("");
const wrapHtml = (inner: string) => `<div style="font:15px/1.55 Arial,sans-serif;color:#1a1a1a;max-width:600px">${inner}</div>`;

// ---------- Documents by purpose (from the site's guides) ----------
const COMMON = ["PAN card", "Passport or OCI card", "NRO bank statement for the relevant period"];
const DOCS: [RegExp, string[]][] = [
  [/property/i, ["Sale deed and the purchase deed (or inheritance papers)", "Buyer's TDS certificate and your AIS / Form 26AS", "Bank statement showing the sale credit", "Cost of improvement bills, if any"]],
  [/rent/i, ["Rent agreement", "Tenant's TDS certificates", "NRO statement showing rent credits", "Municipal tax receipts"]],
  [/inherit/i, ["Will, probate, succession or legal heir certificate", "Death certificate and proof of relationship", "Bank or demat statements of the deceased"]],
  [/nro|fd|interest/i, ["FD interest certificates", "TDS certificates on the interest", "Tax Residency Certificate and Form 10F, if you want the lower treaty rate"]],
  [/share|mutual|dividend/i, ["Capital gains statement from the fund house or broker", "Demat holding statement", "Dividend TDS certificates"]],
  [/gift|maintenance/i, ["Gift deed and proof of relationship", "Bank statement of the sending account"]],
  [/business|vendor/i, ["Invoice and agreement with the overseas party", "Vendor's Tax Residency Certificate, Form 10F and no-PE declaration"]],
];
const docsFor = (purpose: string | null) => {
  const hit = DOCS.find(([re]) => purpose && re.test(purpose));
  return hit ? [...COMMON, ...hit[1]] : [...COMMON, "Documents showing where the money came from (sale deed, rent agreement, will, investment statements)"];
};
const footer = () => para([
  `The NRI Foundation team<br>Form 145 &amp; 146 specialists · <a href="${SITE}">form145form146.com</a><br>${PHONE} (WhatsApp) · ${INFO}`,
  `<span style="color:#777;font-size:12px">We never ask for your internet banking password or OTP. If you don't want reminder emails, reply STOP.</span>`,
]);
const footerText = `The NRI Foundation team\nForm 145 & 146 specialists · ${SITE}\n${PHONE} (WhatsApp) · ${INFO}\n\nWe never ask for your internet banking password or OTP. If you don't want reminder emails, reply STOP.`;

// ---------- Assignment ----------
async function pickOwner(lead: any) {
  const { data: staff } = await db.from("nrif_staff").select("*").eq("active", true).eq("takes_leads", true).order("last_assigned_at", { ascending: true, nullsFirst: true });
  if (!staff?.length) return null;
  const isBank = lead.lead_type === "bank_partner" || lead.channel === "bank";
  const pool = isBank ? staff.filter((s: any) => s.takes_bank_leads) : staff;
  const s = (pool.length ? pool : staff)[0];
  await db.from("nrif_staff").update({ last_assigned_at: new Date().toISOString() }).eq("email", s.email);
  return s;
}

// ---------- 1. New lead ----------
async function onNewLead(id: string) {
  const since = new Date(Date.now() - 15 * 60 * 1000).toISOString();
  const { data: lead, error } = await db.from("nrif_leads").select("*").eq("id", id).is("notified_at", null).gte("created_at", since).maybeSingle();
  if (error) throw error;
  if (!lead) return "nothing to do";
  // claim it first so a retry can't double-send
  const { data: claimed } = await db.from("nrif_leads").update({ notified_at: new Date().toISOString() }).eq("id", id).is("notified_at", null).select("id");
  if (!claimed?.length) return "already handled";

  // Respect an owner a team member picked when adding the lead by hand
  let owner: any = null;
  if (lead.owner_email) owner = (await db.from("nrif_staff").select("*").eq("email", lead.owner_email).maybeSingle()).data;
  if (!owner) owner = await pickOwner(lead);
  const ownerName = owner?.name || owner?.email || null;
  const today = istParts().date;
  await db.from("nrif_leads").update({ owner: ownerName, owner_email: owner?.email ?? null, next_follow_up: today }).eq("id", id);
  await log(id, "assigned", { owner: ownerName, owner_email: owner?.email ?? null });

  // Owner alert (replaces the old info@-only alert)
  const rows: [string, unknown][] = [
    ["Name", lead.name], ["Phone / WhatsApp", lead.phone], ["Email", lead.email], ["Country", lead.country],
    ["Purpose", lead.purpose], ["Amount", lead.amount_band], ["Bank", lead.bank], ["Message", lead.message],
    ["Lead type", lead.lead_type], ["Page", lead.source_page], ["Referrer", lead.referrer],
    ["UTM", [lead.utm_source, lead.utm_medium, lead.utm_campaign].filter(Boolean).join(" / ")],
    ["Received (IST)", ist(lead.created_at)], ["Assigned to", ownerName],
  ];
  const filled = rows.filter(([, v]) => v !== null && v !== undefined && String(v).trim() !== "");
  const willAck = looksLikeEmail(lead.email);
  const note = `Please call or WhatsApp within 2 working hours. ${willAck ? "The client has been sent an automatic acknowledgement with the document checklist." : "No email given, so no automatic acknowledgement was sent."}`;
  // Every new-lead alert copies info@ and all active admins (Vikash, 14 Dec 2026), minus whoever owns the lead
  const to = owner?.email ?? INFO;
  const cc = [...new Set([INFO, ...(await admins())].map((e) => e.toLowerCase()))].filter((e) => e !== to.toLowerCase());
  await send({
    to, cc: cc.length ? cc : undefined,
    replyTo: lead.email || undefined, fromName: "Form145Form146 CRM",
    subject: `[Form145Form146] New enquiry for ${ownerName ?? "the team"}: ${lead.name || "(no name)"}${lead.purpose ? " - " + lead.purpose : ""}`,
    text: filled.map(([k, v]) => `${k}: ${v}`).join("\n") + `\n\n${note}\n\nOpen the CRM: ${CRM}`,
    html: wrapHtml(`<p>${esc(note)}</p><table cellpadding="6" style="border-collapse:collapse;font:14px Arial">${filled.map(([k, v]) => `<tr><td style="color:#555"><b>${esc(k)}</b></td><td>${esc(v).replace(/\n/g, "<br>")}</td></tr>`).join("")}</table><p><a href="${CRM}">Open the CRM</a></p>`),
  });
  await log(id, "owner_alert", { to, cc });

  // Client acknowledgement
  if (willAck) {
    const docs = docsFor(lead.purpose);
    const what = lead.purpose && !/whatsapp|question|other|callback/i.test(lead.purpose) ? ` for <b>${esc(lead.purpose.toLowerCase())}</b>` : "";
    const html = wrapHtml(para([
      `Hi ${esc(first(lead.name))},`,
      `Thank you for contacting The NRI Foundation. We have your enquiry${what}, and ${ownerName ? esc(first(ownerName)) + " from our team" : "a specialist"} will call or WhatsApp you shortly, usually the same working day.`,
      `To save time, here is what banks usually need. Send whatever you have; we will tell you exactly what is missing for your case:`,
    ]) + `<ul style="margin:0 0 12px">${docs.map((d) => `<li>${esc(d)}</li>`).join("")}</ul>` + para([
      `You can reply to this email with the documents, or send them on <a href="${WA}">WhatsApp</a>.`,
      `Our fees: Form 145 filing is free. Form 146 (CA certificate) is ₹999, or ₹1,499 for property sale, inheritance and capital gains, incl. GST. We confirm whether you need Form 146 at all, free.`,
    ]) + footer());
    const text = `Hi ${first(lead.name)},\n\nThank you for contacting The NRI Foundation. We have your enquiry${lead.purpose ? " for " + lead.purpose.toLowerCase() : ""}, and ${ownerName ? first(ownerName) + " from our team" : "a specialist"} will call or WhatsApp you shortly, usually the same working day.\n\nTo save time, here is what banks usually need. Send whatever you have; we will tell you exactly what is missing for your case:\n${docs.map((d) => "- " + d).join("\n")}\n\nYou can reply to this email with the documents, or send them on WhatsApp: ${WA}\n\nOur fees: Form 145 filing is free. Form 146 (CA certificate) is ₹999, or ₹1,499 for property sale, inheritance and capital gains, incl. GST. We confirm whether you need Form 146 at all, free.\n\n${footerText}`;
    await send({ to: lead.email.trim(), subject: "We have your enquiry: The NRI Foundation (Form 145 & 146)", text, html });
    await db.from("nrif_leads").update({ acked_at: new Date().toISOString() }).eq("id", id);
    await log(id, "client_ack", { to: lead.email.trim(), docs: docs.length });
  }
  return "handled";
}

// ---------- 2. Scheduled tick ----------
const NUDGE_DAYS = [2, 5, 10];
const nudgeText = (n: number, lead: any) => {
  const docs = docsFor(lead.purpose);
  const intro = [
    `Just checking in on your Form 145 / 146 request. Once we have your documents, the certificate is usually ready in 24 to 48 working hours.`,
    `Your remittance is still waiting on a few documents. If anything is hard to find, reply and tell us; there is often another way to show the same thing.`,
    `This is our last reminder. We will keep your file open, and you can pick up whenever you are ready by replying to this email or on WhatsApp.`,
  ][n];
  const text = `Hi ${first(lead.name)},\n\n${intro}\n\nThe usual list for your case:\n${docs.map((d) => "- " + d).join("\n")}\n\nReply to this email with the documents, or send them on WhatsApp: ${WA}\n\n${footerText}`;
  const html = wrapHtml(para([`Hi ${esc(first(lead.name))},`, esc(intro), "The usual list for your case:"]) + `<ul style="margin:0 0 12px">${docs.map((d) => `<li>${esc(d)}</li>`).join("")}</ul>` + para([`Reply to this email with the documents, or send them on <a href="${WA}">WhatsApp</a>.`]) + footer());
  return { text, html, subject: n === 2 ? "Last reminder: documents for your Form 145 / 146" : "Documents for your Form 145 / 146" };
};

async function admins() {
  const { data } = await db.from("nrif_staff").select("email,name").eq("role", "admin").eq("active", true);
  return (data ?? []).map((s: any) => s.email);
}
async function team() {
  const { data } = await db.from("nrif_staff").select("email,name").eq("active", true);
  return (data ?? []).map((s: any) => s.email);
}
async function onceToday(kind: string) {
  const { date } = istParts();
  const { data } = await db.from("nrif_lead_events").select("id").is("lead_id", null).eq("kind", kind).contains("detail", { date }).limit(1);
  return !data?.length;
}

async function tick() {
  const out: Record<string, number> = { reminders: 0, escalations: 0, nudges: 0, digest: 0, weekly: 0 };
  const now = Date.now();
  const t = istParts();

  // a) Untouched new leads: remind owner at 2h, escalate to admins 2h after that (working hours only)
  if (workingNow()) {
    const { data: stale } = await db.from("nrif_leads").select("*").eq("stage", "new").lt("created_at", new Date(now - 2 * 3600e3).toISOString()).lt("escalation_level", 2).gte("created_at", new Date(now - 14 * 86400e3).toISOString());
    for (const l of stale ?? []) {
      const lastAt = l.last_escalated_at ? new Date(l.last_escalated_at).getTime() : 0;
      if (l.escalation_level === 1 && now - lastAt < 2 * 3600e3) continue;
      const level = l.escalation_level + 1;
      const to = level === 1 ? (l.owner_email || INFO) : await admins();
      const subj = level === 1 ? `[Form145Form146] Reminder: ${l.name} is still waiting for a call` : `[Form145Form146] Escalation: ${l.name} not contacted (owner ${l.owner ?? "none"})`;
      const body = `${l.name} (${l.purpose ?? "no purpose"}, ${l.phone ?? "no phone"}) came in on ${ist(l.created_at)} IST and is still at stage "new".\n\nPlease call or WhatsApp, then move the stage to "contacted" in the CRM: ${CRM}`;
      await send({ to, subject: subj, text: body, html: wrapHtml(para([esc(body).replace(/\n/g, "<br>")])), fromName: "Form145Form146 CRM" });
      await db.from("nrif_leads").update({ escalation_level: level, last_escalated_at: new Date().toISOString() }).eq("id", l.id);
      await log(l.id, level === 1 ? "owner_reminder" : "escalation", { to });
      level === 1 ? out.reminders++ : out.escalations++;
    }
  }

  // b) Client document reminders: day 2, 5, 10 after stage moved to docs_pending (10 AM to 7 PM IST)
  if (t.hour >= 10 && t.hour < 19) {
    const { data: pend } = await db.from("nrif_leads").select("*").eq("stage", "docs_pending").lt("doc_nudges", 3).eq("auto_email_opt_out", false).not("email", "is", null);
    for (const l of pend ?? []) {
      if (!looksLikeEmail(l.email)) continue;
      const due = new Date(l.stage_changed_at ?? l.updated_at).getTime() + NUDGE_DAYS[l.doc_nudges] * 86400e3;
      if (now < due) continue;
      const m = nudgeText(l.doc_nudges, l);
      await send({ to: l.email.trim(), subject: m.subject, text: m.text, html: m.html });
      const n = l.doc_nudges + 1;
      const patch: Record<string, unknown> = { doc_nudges: n, last_nudge_at: new Date().toISOString() };
      if (n === 3) patch.next_follow_up = new Date(now + 2 * 86400e3).toISOString().slice(0, 10);
      await db.from("nrif_leads").update(patch).eq("id", l.id);
      await log(l.id, "client_doc_reminder", { n, to: l.email.trim() });
      if (n === 3) await log(l.id, "needs_call", { reason: "3 document reminders sent, no documents yet" });
      out.nudges++;
    }
  }

  // c) 9 AM IST daily digest (Mon-Sat) and Monday weekly report
  if (t.hour >= 9 && t.weekday !== "Sun" && await onceToday("digest")) {
    const { data: open } = await db.from("nrif_leads").select("id,name,purpose,phone,stage,owner,next_follow_up,created_at,ai_suggestion").not("stage", "in", "(won,lost,remittance_done)").order("created_at", { ascending: false });
    const all = open ?? [];
    const yday = new Date(now - 86400e3).toISOString();
    const fresh = all.filter((l: any) => l.created_at >= yday);
    const due = all.filter((l: any) => l.next_follow_up && l.next_follow_up <= t.date);
    const overdue = due.filter((l: any) => l.next_follow_up < t.date);
    const byOwner: Record<string, number> = {};
    all.forEach((l: any) => { byOwner[l.owner ?? "Unassigned"] = (byOwner[l.owner ?? "Unassigned"] ?? 0) + 1; });
    const line = (l: any) => `${l.name} · ${l.purpose ?? "-"} · ${l.phone ?? "-"} · ${l.stage} · ${l.owner ?? "unassigned"}${l.next_follow_up ? " · follow up " + l.next_follow_up : ""}${l.ai_suggestion ? "\n    Next step: " + l.ai_suggestion.split("\n")[0] : ""}`;
    const sec = (h: string, ls: any[]) => `${h} (${ls.length})\n${ls.length ? ls.map((l) => "  - " + line(l)).join("\n") : "  none"}`;
    const text = [sec("New in the last 24 hours", fresh), sec("Follow-ups due today or overdue", due), `Open leads by owner\n${Object.entries(byOwner).map(([k, v]) => `  - ${k}: ${v}`).join("\n") || "  none"}`, `Open the CRM: ${CRM}`].join("\n\n");
    const recipients = await team();
    if (recipients.length) {
      await send({ to: recipients, cc: INFO, fromName: "Form145Form146 CRM", subject: `[Form145Form146] Daily digest ${t.date}: ${fresh.length} new, ${due.length} due, ${overdue.length} overdue`, text, html: wrapHtml(`<pre style="font:14px/1.5 Arial,sans-serif;white-space:pre-wrap">${esc(text)}</pre>`) });
    }
    await log(null, "digest", { date: t.date, fresh: fresh.length, due: due.length, overdue: overdue.length });
    out.digest = 1;

    if (t.weekday === "Mon") {
      const weekAgo = new Date(now - 7 * 86400e3).toISOString();
      const { data: wk } = await db.from("nrif_leads").select("stage,owner,utm_source,channel,purpose,created_at").gte("created_at", weekAgo);
      const { data: moved } = await db.from("nrif_leads").select("stage").gte("stage_changed_at", weekAgo);
      const count = (arr: any[], key: (x: any) => string) => Object.entries(arr.reduce((m: any, x: any) => { const k = key(x) || "-"; m[k] = (m[k] ?? 0) + 1; return m; }, {})).sort((a: any, b: any) => b[1] - a[1]).map(([k, v]) => `  - ${k}: ${v}`).join("\n") || "  none";
      const w = wk ?? [];
      const rep = [`Leads in the last 7 days: ${w.length}`, `By source\n${count(w, (x) => x.utm_source || x.channel)}`, `By purpose\n${count(w, (x) => x.purpose)}`, `By owner\n${count(w, (x) => x.owner)}`, `Stage changes this week\n${count(moved ?? [], (x) => x.stage)}`, `Open the CRM: ${CRM}`].join("\n\n");
      await send({ to: await admins(), cc: INFO, fromName: "Form145Form146 CRM", subject: `[Form145Form146] Weekly pipeline report: ${w.length} new leads`, text: rep, html: wrapHtml(`<pre style="font:14px/1.5 Arial,sans-serif;white-space:pre-wrap">${esc(rep)}</pre>`) });
      await log(null, "weekly_report", { date: t.date, leads: w.length });
      out.weekly = 1;
    }
  }
  return out;
}

// ---------- 3. Social agent: intake from the weekly content job, publishing to Facebook + Instagram ----------
const GRAPH = "https://graph.facebook.com/v21.0";
async function cfg(keys: string[]) {
  const { data } = await db.from("nrif_agent_config").select("key,value").in("key", keys);
  return Object.fromEntries((data ?? []).map((r: any) => [r.key, r.value]));
}
const b64bytes = (b64: string) => Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));

async function intake(p: any) {
  // p: { scheduled_at, platforms?, kind?, title?, caption, link?, source?, image_png_base64? | image_jpeg_base64? }
  if (!p?.caption || !p?.scheduled_at) throw new Error("caption and scheduled_at required");
  let replaceId: string | null = null;
  if (p.source) {
    const { data: dup } = await db.from("nrif_social_posts").select("id,status").eq("source", p.source).limit(1);
    if (dup?.length && !(p.replace && dup[0].status === "draft")) return { skipped: "duplicate source", id: dup[0].id };
    if (dup?.length) replaceId = dup[0].id;
  }
  let image_url: string | null = null;
  const b64 = p.image_jpeg_base64 || p.image_png_base64;
  if (b64) {
    const jpg = !!p.image_jpeg_base64;
    const path = `posts/${String(p.scheduled_at).slice(0, 10)}/${crypto.randomUUID()}.${jpg ? "jpg" : "png"}`;
    const up = await db.storage.from("nrif-social").upload(path, b64bytes(b64), { contentType: jpg ? "image/jpeg" : "image/png" });
    if (up.error) throw up.error;
    image_url = db.storage.from("nrif-social").getPublicUrl(path).data.publicUrl;
  }
  const row = {
    scheduled_at: p.scheduled_at, platforms: p.platforms ?? ["facebook", "instagram"], kind: p.kind ?? (image_url ? "image" : "text"),
    title: p.title ?? null, caption: p.caption, link: p.link ?? null, source: p.source ?? null, image_url, status: "draft",
  };
  const { data, error } = replaceId ? await db.from("nrif_social_posts").update(row).eq("id", replaceId).select("id").single()
    : await db.from("nrif_social_posts").insert(row).select("id").single();
  if (error) throw error;
  return { id: data.id, image_url };
}

async function intakeDone(note?: string) {
  const { data } = await db.from("nrif_social_posts").select("scheduled_at,title,caption").eq("status", "draft").gte("scheduled_at", new Date().toISOString()).order("scheduled_at");
  const list = (data ?? []).map((x: any) => `- ${ist(x.scheduled_at)} IST: ${x.title || x.caption.slice(0, 70)}`).join("\n");
  const text = `${data?.length ?? 0} posts are waiting for your approval. Only approved posts are published.\n\n${list}\n\n${note ? note + "\n\n" : ""}Review them: ${CRM}#social`;
  await send({ to: await admins(), cc: INFO, fromName: "Form145Form146 Social", subject: `[Form145Form146] Next week's posts are ready for approval (${data?.length ?? 0})`, text, html: wrapHtml(`<pre style="font:14px/1.5 Arial,sans-serif;white-space:pre-wrap">${esc(text)}</pre>`) });
  await log(null, "social_ready", { date: istParts().date, drafts: data?.length ?? 0 });
}

async function graph(path: string, params: Record<string, string>, method = "POST") {
  const url = `${GRAPH}/${path}`;
  const r = method === "GET" ? await fetch(url + "?" + new URLSearchParams(params)) : await fetch(url, { method, body: new URLSearchParams(params) });
  const j = await r.json();
  if (j.error) throw new Error(`Meta: ${j.error.message}`);
  return j;
}

async function publishDue() {
  const c = await cfg(["meta_page_id", "meta_page_token", "meta_ig_user_id"]);
  if (!c.meta_page_token) return 0;
  let n = 0;
  // Finish reels whose Instagram container was still processing
  const { data: inflight } = await db.from("nrif_social_posts").select("*").eq("status", "publishing").not("ig_container_id", "is", null);
  for (const p of inflight ?? []) {
    try {
      const st = await graph(p.ig_container_id, { fields: "status_code", access_token: c.meta_page_token }, "GET");
      if (st.status_code === "FINISHED") {
        const pub = await graph(`${c.meta_ig_user_id}/media_publish`, { creation_id: p.ig_container_id, access_token: c.meta_page_token });
        await db.from("nrif_social_posts").update({ ig_media_id: pub.id, status: "published", published_at: new Date().toISOString() }).eq("id", p.id);
        n++;
      } else if (st.status_code === "ERROR" || Date.now() - new Date(p.updated_at).getTime() > 6 * 3600e3) {
        await db.from("nrif_social_posts").update({ status: "failed", error: "Instagram could not process the video" }).eq("id", p.id);
      }
    } catch (e) { await db.from("nrif_social_posts").update({ status: "failed", error: (e as Error).message }).eq("id", p.id); }
  }
  const { data: due } = await db.from("nrif_social_posts").select("*").eq("status", "approved").lte("scheduled_at", new Date().toISOString()).order("scheduled_at").limit(5);
  for (const p of due ?? []) {
    const caption = p.caption;
    const patch: Record<string, unknown> = {};
    const errs: string[] = [];
    try {
      if (p.platforms.includes("facebook") && c.meta_page_id) {
        const fbText = p.link ? `${caption}\n\n${p.link}` : caption;
        const r = p.kind === "reel" && p.video_url ? await graph(`${c.meta_page_id}/videos`, { file_url: p.video_url, description: fbText, access_token: c.meta_page_token })
          : p.image_url ? await graph(`${c.meta_page_id}/photos`, { url: p.image_url, message: fbText, access_token: c.meta_page_token })
          : await graph(`${c.meta_page_id}/feed`, { message: caption, ...(p.link ? { link: p.link } : {}), access_token: c.meta_page_token });
        patch.fb_post_id = r.post_id || r.id;
      }
    } catch (e) { errs.push((e as Error).message); }
    let waiting = false;
    try {
      if (p.platforms.includes("instagram") && c.meta_ig_user_id && (p.image_url || p.video_url)) {
        const igCaption = p.link ? `${caption}\n\nLink in bio: form145form146.com` : caption;
        if (p.kind === "reel" && p.video_url) {
          const ct = await graph(`${c.meta_ig_user_id}/media`, { media_type: "REELS", video_url: p.video_url, caption: igCaption, share_to_feed: "true", access_token: c.meta_page_token });
          patch.ig_container_id = ct.id; waiting = true;
        } else {
          const ct = await graph(`${c.meta_ig_user_id}/media`, { image_url: p.image_url, caption: igCaption, access_token: c.meta_page_token });
          const pub = await graph(`${c.meta_ig_user_id}/media_publish`, { creation_id: ct.id, access_token: c.meta_page_token });
          patch.ig_media_id = pub.id;
        }
      }
    } catch (e) { errs.push((e as Error).message); }
    patch.error = errs.length ? errs.join(" | ") : null;
    patch.status = waiting ? "publishing" : (patch.fb_post_id || patch.ig_media_id) ? "published" : "failed";
    if (patch.status === "published") patch.published_at = new Date().toISOString();
    await db.from("nrif_social_posts").update(patch).eq("id", p.id);
    await log(null, "social_post", { id: p.id, status: patch.status, error: patch.error });
    if (patch.status === "failed") {
      await send({ to: await admins(), fromName: "Form145Form146 Social", subject: `[Form145Form146] A scheduled post failed to publish`, text: `Post "${p.title || p.caption.slice(0, 60)}" failed: ${patch.error}\n\n${CRM}#social`, html: wrapHtml(para([esc(`Post "${p.title || p.caption.slice(0, 60)}" failed: ${patch.error}`), `<a href="${CRM}#social">Open the Social tab</a>`])) });
    }
    n++;
  }
  return n;
}

Deno.serve(async (req) => {
  try {
    const body = await req.json().catch(() => ({}));
    if (body.job === "tick") {
      const { data: cfg } = await db.from("nrif_agent_config").select("value").eq("key", "agent_key").maybeSingle();
      if (!cfg?.value || body.key !== cfg.value) return new Response("forbidden", { status: 403 });
      const out = await tick();
      try { out.social = await publishDue(); } catch (e) { console.error(e); out.social_error = 1; }
      return Response.json(out);
    }
    if (body.job === "intake" || body.job === "intake_done") {
      const { data: k } = await db.from("nrif_agent_config").select("value").eq("key", "intake_key").maybeSingle();
      if (!k?.value || body.key !== k.value) return new Response("forbidden", { status: 403 });
      if (body.job === "intake_done") { await intakeDone(body.note); return Response.json({ ok: true }); }
      if (body.post === undefined && body.list) {
        // Context for the content job: recent posts, and which sources and purposes brought leads in the last 14 days
        const since = new Date(Date.now() - 14 * 86400e3).toISOString();
        const { data: posts } = await db.from("nrif_social_posts").select("scheduled_at,title,source,status,link").order("scheduled_at", { ascending: false }).limit(80);
        const { data: leads } = await db.from("nrif_leads").select("purpose,utm_source,utm_campaign,channel").gte("created_at", since);
        return Response.json({ posts, leads });
      }
      return Response.json(await intake(body.post));
    }
    if (body.id) return new Response(await onNewLead(String(body.id)), { status: 200 });
    return new Response("missing id", { status: 400 });
  } catch (e) {
    console.error(e);
    return new Response("error: " + (e as Error).message, { status: 500 });
  }
});
