// Sends the week's posts to the approval queue in the CRM (Supabase function nrif-lead-notify, job "intake").
// Usage: NRIF_INTAKE_KEY=... node social/push-posts.js posts.json [note]   (add "replace": true to a post to update a draft with the same source)
// PNG images are converted to JPEG first (Instagram accepts JPEG only).
// If fetch fails behind a proxy, run with NODE_USE_ENV_PROXY=1 (and NODE_EXTRA_CA_CERTS=<proxy CA> if your environment has one).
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
  let browser = null;
  const toJpeg = async (file) => {
    if (!browser) browser = await require("playwright").chromium.launch();
    const page = await browser.newPage({ viewport: { width: 1080, height: 1080 } });
    await page.setContent(`<body style="margin:0"><img id="i" src="data:image/png;base64,${fs.readFileSync(file).toString("base64")}" style="display:block"></body>`);
    const box = await page.$eval("#i", (i) => ({ w: i.naturalWidth, h: i.naturalHeight }));
    await page.setViewportSize({ width: box.w, height: box.h });
    const buf = await page.screenshot({ type: "jpeg", quality: 92, clip: { x: 0, y: 0, width: box.w, height: box.h } });
    await page.close();
    return buf.toString("base64");
  };
  let ok = 0;
  for (const p of posts) {
    const post = { ...p };
    if (p.image) {
      post.image_jpeg_base64 = /\.png$/i.test(p.image) ? await toJpeg(p.image) : fs.readFileSync(p.image).toString("base64");
      delete post.image;
    }
    try { console.log(p.scheduled_at, await call({ job: "intake", post })); ok++; }
    catch (e) { console.error("FAILED", p.scheduled_at, e.message); }
  }
  if (browser) await browser.close();
  if (process.argv[3] !== "--no-email") await call({ job: "intake_done", note: process.argv[3] || "" });
  console.log(`${ok}/${posts.length} posts queued${process.argv[3] !== "--no-email" ? "; approval email sent" : ""}.`);
})();
