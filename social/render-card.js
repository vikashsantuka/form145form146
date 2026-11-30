// Renders branded 1080x1080 JPEG post cards for the social agent.
// Usage: node social/render-card.js cards.json outdir
// cards.json: [{ "file": "2026-12-15", "tag": "NRO ACCOUNT", "headline": "…", "lines": ["…", "…"], "slides"?: [{tag,headline,lines}] }]
// A card with "slides" renders file-1.jpg, file-2.jpg … (carousel); otherwise file.jpg.
const fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const root = path.resolve(__dirname, "..");
const font = (f) => "data:font/woff2;base64," + fs.readFileSync(path.join(root, "src/assets/fonts", f)).toString("base64");
const fontsDir = fs.readdirSync(path.join(root, "src/assets/fonts"));
const pick = (p) => fontsDir.find((f) => f.startsWith(p) && f.includes("latin-") === false && f.endsWith(".woff2")) || fontsDir.find((f) => f.startsWith(p));
const logo = "data:image/png;base64," + fs.readFileSync(path.join(root, "src/assets/nri-foundation-logo@2x.png")).toString("base64");
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
// **text** in a line becomes orange bold
const rich = (s) => esc(s).replace(/\*\*(.+?)\*\*/g, '<b class="hl">$1</b>');

function html(c, n, total) {
  const long = c.headline.length > 60;
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Inter;src:url(${font(pick("Inter-latin-"))}) format("woff2");font-weight:100 900}
@font-face{font-family:Jakarta;src:url(${font(pick("PlusJakartaSans-latin-"))}) format("woff2");font-weight:200 800}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1080px;background:#f5f7fb;font-family:Inter,sans-serif;color:#2b3a52;position:relative;overflow:hidden}
.logo{position:absolute;left:72px;top:56px;background:#fff;border-radius:16px;padding:14px 18px;box-shadow:0 2px 10px rgba(15,36,64,.06)}
.logo img{height:68px;display:block}
.count{position:absolute;right:72px;top:84px;font:600 26px Inter;color:#5d6c82}
.body{position:absolute;left:72px;right:72px;top:264px}
.tag{display:inline-block;background:#b5540d;color:#fff;font:800 32px Inter;letter-spacing:2px;padding:14px 24px;border-radius:10px;text-transform:uppercase}
h1{font:800 ${long ? 64 : 76}px/1.1 Inter;color:#12355f;margin:36px 0 34px;letter-spacing:-1px}
p{font:500 37px/1.45 Inter;margin:0 0 14px}
.hl{color:#b5540d;font-weight:800}
.bar{position:absolute;left:0;right:0;bottom:0;height:130px;background:#b5540d;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 72px;font:700 38px Inter}
.bar span:last-child{font-weight:500;font-size:32px}
</style></head><body>
<div class="logo"><img src="${logo}"></div>${total > 1 ? `<div class="count">${n} / ${total}</div>` : ""}
<div class="body"><div class="tag">${esc(c.tag || "NRI FOUNDATION")}</div><h1>${esc(c.headline)}</h1>${(c.lines || []).map((l) => `<p>${rich(l)}</p>`).join("")}</div>
<div class="bar"><span>WhatsApp +91 78900 00890</span><span>form145form146.com</span></div>
</body></html>`;
}

(async () => {
  const [, , input, outdir] = process.argv;
  const cards = JSON.parse(fs.readFileSync(input, "utf8"));
  fs.mkdirSync(outdir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
  for (const c of cards) {
    const slides = c.slides && c.slides.length ? c.slides : [c];
    for (let i = 0; i < slides.length; i++) {
      await page.setContent(html(slides[i], i + 1, slides.length), { waitUntil: "load" });
      const name = slides.length > 1 ? `${c.file}-${i + 1}.jpg` : `${c.file}.jpg`;
      await page.screenshot({ path: path.join(outdir, name), type: "jpeg", quality: 90 });
      console.log(path.join(outdir, name));
    }
  }
  await browser.close();
})();
