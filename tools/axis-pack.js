// Axis Bank pack: cover/checklist page + Axis's own forms (from bank-forms-source/axis-bank), merged into src/assets/forms/axis-bank.pdf.
// Run: node tools/axis-pack.js && pdfunite /tmp/axis-cover.pdf bank-forms-source/axis-bank/*.pdf src/assets/forms/axis-bank.pdf
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
await p.setContent(`<html><head><meta charset="utf-8"><style>@page{size:A4;margin:16mm}body{font:12px/1.55 Helvetica,Arial,sans-serif;color:#111}h1{color:#12355f;font-size:20px;margin:0}
.top{border-bottom:3px solid #b3540c;padding-bottom:8px;margin-bottom:14px}h2{font-size:13px;background:#eaf0f8;color:#12355f;padding:5px 8px;margin:16px 0 6px}li{margin-bottom:4px}.note{background:#fff5e8;border:1px solid #e3b27a;padding:8px 10px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #cfd8e3;padding:5px 7px;text-align:left;vertical-align:top}th{background:#f4f7fb}</style></head><body>
<div class="top"><h1>Axis Bank: outward remittance form pack</h1><div>Form 145 / Form 146 (formerly 15CA / 15CB) · NRI Foundation · Form145Form146.com</div></div>
<div class="note"><b>This pack includes Axis Bank's own forms</b> (pages 2 onwards). Banks update forms without notice, so if your branch asks for a newer version, email <b>info@form145form146.com</b> with "Axis Bank forms" and we send the current set the same working day.</div>
<h2>Forms in this pack</h2><table><tr><th>Form</th><th>Use it when</th><th>Pages</th></tr>
<tr><td>Retail outward remittance application cum Form A2 (version in force from 1 April 2026)</td><td>Every remittance abroad. NRIs also fill the non-resident annexure and the NRO declarations.</td><td>2 to 6</td></tr>
<tr><td>Declaration for remittance from sale of immovable property</td><td>The money comes from selling a flat, house or plot in India.</td><td>7</td></tr>
<tr><td>Application for transfer of funds from NRO to NRE account</td><td>You are moving NRO money (sale proceeds, rent, FD maturity, interest) to your NRE account. Limit USD 1 million a financial year.</td><td>8 to 9</td></tr></table>
<h2>What Axis Bank usually asks for (NRO outward remittance)</h2><ol>
<li>Form 146 (CA certificate) with UDIN</li><li>Form 145 acknowledgement from the income tax portal</li><li>Form A2 (included in this pack) with the correct purpose code</li>
<li>Property sale declaration or NRO to NRE form (included), signed, where it applies</li><li>PAN card and passport or OCI card</li><li>Source-of-funds documents: sale deed, rent agreement, will or succession papers, FD/interest certificates</li>
<li>Beneficiary details abroad: account number or IBAN, SWIFT/BIC, bank name and address</li><li>Tax Residency Certificate and Form 10F if a DTAA rate is used</li></ol>
<h2>Tips</h2><ul><li>Use the same name spelling as on your Axis Bank account on every document.</li><li>The rupee amount on Form A2 must match Form 145 and Form 146.</li><li>For large amounts, ask your relationship manager about the bank's preferential rate before submitting.</li><li>Keep the SWIFT copy (MT103) for your overseas bank.</li></ul>
<h2>Let us do it for you</h2><p>Form 145 free · Form 146 with all Axis Bank paperwork ₹999 (standard) or ₹1,499 (property sale, inheritance, capital gains), incl. GST. Start at <b>form145form146.com/get-started</b>.</p></body></html>`);
await p.pdf({ path: '/tmp/axis-cover.pdf', format: 'A4', printBackground: true }); await b.close(); })();
