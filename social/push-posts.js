// Sends the week's posts to the approval queue in the CRM (Supabase function nrif-lead-notify, job "intake").
// Usage: NRIF_INTAKE_KEY=... node social/push-posts.js posts.json [note]
//        NRIF_INTAKE_KEY=... node social/push-posts.js --context      (prints recent posts + lead sources as JSON)
// posts.json: [{ "scheduled_at": "2026-12-15T09:30:00+05:30", "title": "...", "caption": "...", "link": "https://...", "source": "agent:2026-12-15", "image": "out/2026-12-15.jpg" }]
const fs = require("fs");
const URL_ = "https://wgleiobzdkkckkpucvbm.supabase.co/functions/v1/nrif-lead-notify";
const key = process.env.NRIF_INTAKE_KEY;
if (!key) { console.error("Set NRIF_INTAKE_KEY"); process.exit(1); }
const call = async (body) => {
  const r = await fetch(URL_, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ key, ...body }) });
  const t = await r.text();
  if (!r.ok) throw new Error(`${r.status} ${t}`);
  return t;
};
(async () => {
  if (process.argv[2] === "--context") { console.log(await call({ job: "intake", list: true })); return; }
  const posts = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  let ok = 0;
  for (const p of posts) {
    const post = { ...p };
    if (p.image) {
      const b64 = fs.readFileSync(p.image).toString("base64");
      if (/\.png$/i.test(p.image)) post.image_png_base64 = b64; else post.image_jpeg_base64 = b64;
      delete post.image;
    }
    try { console.log(p.scheduled_at, await call({ job: "intake", post })); ok++; }
    catch (e) { console.error("FAILED", p.scheduled_at, e.message); }
  }
  await call({ job: "intake_done", note: process.argv[3] || "" });
  console.log(`${ok}/${posts.length} posts queued; approval email sent.`);
})();
