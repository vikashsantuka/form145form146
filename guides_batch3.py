"""Guide pages added 1 Dec 2026 (SEO content hub, batch 3): 18 guides, taking the hub to 42.

Same format as guides_more.py: slug, cat, seo, h1, desc, read, body (HTML), faqs [(q, a)].
Placeholders: {get-started}, {pricing}, {g:<guide-slug>}, {p:<page-slug>}, {price_std}, {price_complex}.
Educational wording; rates are stated "at the time of writing" where they change often.
"""

BATCH3_GUIDES = [
    dict(slug="form-145-vs-form-146-difference", cat="basics",
         seo="Form 145 vs Form 146: the difference (old 15CA vs 15CB) explained",
         h1="Form 145 vs Form 146: what is the difference?",
         desc="Form 145 is your own online declaration; Form 146 is a Chartered Accountant's certificate. Who files each one, when you need both, and the order they are done in.",
         read="4 min", body="""
<p>Banks almost always ask for the two forms together, so they are easy to confuse. They do different jobs and are signed by different people.</p>
<div class="table-wrap"><table><thead><tr><th></th><th>Form 145 (old 15CA)</th><th>Form 146 (old 15CB)</th></tr></thead><tbody>
<tr><td>What it is</td><td>A declaration by the person sending the money</td><td>A certificate by a practising Chartered Accountant</td></tr>
<tr><td>Who signs</td><td>You (or the paying company), from your PAN login</td><td>The CA, with a UDIN</td></tr>
<tr><td>Where it is filed</td><td>Income tax e-filing portal</td><td>Income tax e-filing portal, from the CA's login</td></tr>
<tr><td>What it says</td><td>Who is paying whom, how much, why, and what tax was paid</td><td>The nature of the money, the tax due, the rate applied and any treaty (DTAA) benefit</td></tr>
<tr><td>Always needed?</td><td>Yes, for most remittances (in a short form when no certificate is needed)</td><td>Only when the payment is taxable and above ₹5 lakh in the year</td></tr>
<tr><td>Our fee</td><td>Free</td><td>{price_std} standard, {price_complex} property, inheritance or capital gains, incl. GST</td></tr>
</tbody></table></div>
<h2>The order matters</h2>
<ol><li>The CA prepares and uploads Form 146.</li><li>You accept it on the portal and file Form 145, which picks up the Form 146 details.</li><li>Both acknowledgements go to your bank with Form A2.</li></ol>
<p>If the two forms do not match exactly (amount, currency, beneficiary, purpose), the bank sends them back. That mismatch is the single most common rejection. See <a href="{g:why-banks-reject-remittances}">why banks reject remittances</a>.</p>
<h2>Can I file Form 145 without Form 146?</h2>
<p>Yes, when the money is not taxable or the amount is under the ₹5 lakh threshold. You then file a shorter part of Form 145 on your own. Use the <a href="{p:form-146-checker}">30-second Form 146 checker</a> to see which applies.</p>
""", faqs=[
        ("Is Form 145 the same as 15CA?", "Yes. From 1 April 2026 Form 15CA became Form 145 and Form 15CB became Form 146 under the Income-tax Act, 2025."),
        ("Who issues Form 146?", "Only a practising Chartered Accountant can issue Form 146. It carries a UDIN that your bank can verify."),
        ("Do I need both forms every time?", "You need Form 145 for most remittances. Form 146 is added when the payment is taxable and above ₹5 lakh in the financial year."),
    ]),

    dict(slug="verify-form-146-udin", cat="basics",
         seo="How to verify a Form 146 (15CB) CA certificate with UDIN",
         h1="How to check your Form 146 is genuine: verifying the UDIN",
         desc="Every Form 146 must carry a UDIN from the CA's institute. How to verify it online in a minute, what a fake certificate looks like and why banks check it.",
         read="4 min", body="""
<p>A Form 146 is only valid if it is issued by a practising Chartered Accountant. Since 2019, every certificate a CA signs must carry a <b>UDIN</b>, a Unique Document Identification Number generated on the Institute of Chartered Accountants of India (ICAI) portal. Banks increasingly check it, so you should too.</p>
<h2>How to verify a UDIN</h2>
<ol><li>Open the ICAI UDIN verification page (udin.icai.org) and choose "Verify UDIN".</li><li>Enter the 18-character UDIN printed on your Form 146, the CA's membership number and the date of the certificate.</li><li>The portal shows whether it is valid and the type of document it was generated for.</li></ol>
<h2>Warning signs</h2>
<ul><li>No UDIN, or a UDIN that does not verify</li><li>A certificate dated before 1 April 2026 that still says "Form 15CB" for a new remittance</li><li>Very low prices with no questions asked about your documents. A real CA needs the source of funds to certify tax.</li><li>The certificate was not uploaded on the e-filing portal, so Form 145 cannot pick it up</li></ul>
<h2>Why it matters</h2>
<p>A wrong certificate does not just delay your transfer. If tax was under-certified, the tax department can follow up later. Every Form 146 we deliver is issued by a practising CA with a UDIN, uploaded on the portal and matched to your Form 145. <a href="{get-started}">Start a free check</a>.</p>
""", faqs=[
        ("What is a UDIN?", "A Unique Document Identification Number generated by a CA on the ICAI portal for each certificate they sign. It lets anyone verify the certificate is genuine."),
        ("Will my bank verify the UDIN?", "Many banks do, especially for large amounts. A certificate without a valid UDIN is usually rejected."),
    ]),

    dict(slug="how-long-form-145-146-takes", cat="basics",
         seo="How long does Form 145 / 146 (15CA/15CB) take? Realistic timeline",
         h1="How long do Form 145 and Form 146 take? A realistic timeline",
         desc="From documents to money in your overseas account: how long each step takes, what slows it down, and how to finish in two or three working days.",
         read="4 min", body="""
<p>The forms themselves are quick. What takes time is collecting papers and waiting on the bank. Here is a typical timeline for a straightforward case.</p>
<div class="table-wrap"><table><thead><tr><th>Step</th><th>Typical time</th></tr></thead><tbody>
<tr><td>Free check of your case and document list</td><td>Same day</td></tr>
<tr><td>You send documents</td><td>Depends on you, often 1 day</td></tr>
<tr><td>CA prepares and uploads Form 146</td><td>24 to 48 hours</td></tr>
<tr><td>Form 145 filed with you</td><td>15 minutes, same day</td></tr>
<tr><td>Bank processes the remittance</td><td>1 to 3 working days</td></tr>
<tr><td>Money reaches the overseas account</td><td>1 to 2 working days after the bank sends it</td></tr>
</tbody></table></div>
<h2>What slows it down</h2>
<ul><li>A missing purchase deed or TDS certificate on a property sale</li><li>TDS deducted by a buyer or tenant but not showing in Form 26AS</li><li>Name mismatches between PAN, passport and bank account</li><li>Branches asking for originals or wet signatures</li><li>Amounts close to the USD 1 million yearly limit</li></ul>
<h2>How to finish fast</h2>
<p>Use our <a href="{g:documents-required-form-145-146}">documents checklist</a> before you start, and ask your bank in advance whether it accepts the forms by email or internet banking. If you are in a hurry, <a href="{get-started}">tell us your deadline</a> and we will plan backwards from it.</p>
""", faqs=[
        ("Can Form 146 be issued the same day?", "For simple cases with complete documents, often yes. Property and inheritance cases usually take 24 to 48 hours because the CA has to work out the gain."),
        ("Is there a validity period for Form 145?", "Banks usually want the forms to be recent and to match the remittance exactly. If the amount or beneficiary changes, the forms are redone."),
    ]),

    dict(slug="form-a2-outward-remittance", cat="basics",
         seo="Form A2 for outward remittance: what it is and how to fill it (NRIs)",
         h1="Form A2: the bank form that goes with Form 145 and 146",
         desc="Form A2 is the FEMA application your bank needs to buy foreign currency and send it abroad. What it asks, which purpose code to choose and common mistakes.",
         read="5 min", body="""
<p>Form 145 and Form 146 are income tax forms. Form A2 is different: it is the <b>foreign exchange (FEMA) application</b> to your bank to buy foreign currency and send it abroad. Almost every outward remittance needs one.</p>
<h2>What Form A2 asks for</h2>
<ul><li>Your name, PAN and account to debit</li><li>Beneficiary name, address, account or IBAN, SWIFT/BIC and bank address</li><li>Amount and currency</li><li>The <b>purpose code</b> (an RBI code starting with S, describing why the money is going)</li><li>A declaration that you are within FEMA limits for the year</li></ul>
<h2>Choosing the purpose code</h2>
<p>The purpose code on Form A2 must match the nature of payment in Form 145 and Form 146. A rent repatriation coded as "gift", for example, will be queried. Our <a href="{g:purpose-codes-for-remittance}">purpose codes guide</a> lists the common ones.</p>
<h2>Bank versions</h2>
<p>Each bank prints its own Form A2, often combined with its outward remittance request. Some accept it online. You can <a href="{p:bank-forms}">get your bank's forms here</a>.</p>
<h2>Common mistakes</h2>
<ul><li>Beneficiary name different from the name on the overseas account</li><li>Missing intermediary bank details for some currencies</li><li>Amount on A2 differs from Form 145 because of rounding or charges</li><li>Unsigned pages or a signature that does not match bank records</li></ul>
<p>We fill Form A2 with your Form 145 and Form 146 at no extra charge, so all three match. <a href="{get-started}">Get a free check</a>.</p>
""", faqs=[
        ("Is Form A2 the same as Form 145?", "No. Form A2 is a FEMA application to your bank. Form 145 is an income tax declaration on the e-filing portal. Most remittances need both."),
        ("Do I need Form A2 for an NRE transfer?", "Banks usually still ask for a remittance request with a purpose code, even when no Form 145 or 146 is needed."),
    ]),

    dict(slug="convert-savings-account-to-nro", cat="limits",
         seo="Moved abroad? Convert your savings account to NRO (FEMA rules 2026)",
         h1="Moved abroad? Why you must convert your savings account to NRO",
         desc="Once you become an NRI, FEMA requires your resident savings accounts to be redesignated as NRO. How to do it, what happens to FDs and joint accounts, and the risks of not doing it.",
         read="5 min", body="""
<p>Many people keep using their old savings account for years after moving abroad. Under FEMA, once you become a non-resident, your resident accounts should be <b>redesignated as NRO accounts</b> promptly. It is a simple step that also makes later repatriation smoother.</p>
<h2>How to convert</h2>
<ol><li>Write to your bank (most have an online or email process) asking to change your status to NRI.</li><li>Submit passport, visa or residence permit, overseas address proof and an updated KYC form.</li><li>The bank redesignates the account and your FDs as NRO and updates the TDS rate.</li></ol>
<h2>What changes</h2>
<ul><li>Interest becomes taxed with TDS at the non-resident rate (about 30% plus surcharge and cess), unless you claim a treaty rate. See <a href="{g:tds-on-nro-fd-interest}">TDS on NRO interest</a>.</li><li>Money going abroad from the account needs Form 145 and, above the threshold, Form 146.</li><li>You can open an NRE account alongside for money you earn abroad.</li></ul>
<h2>Joint accounts</h2>
<p>An NRO account can be held jointly with residents and other NRIs. An NRE account can be joint with a resident close relative only on a "former or survivor" basis.</p>
<h2>What if I never converted?</h2>
<p>Convert now. Banks see this often. Interest earned while you were non-resident may have had too little TDS, so check your tax position before the next remittance. <a href="{get-started}">We can review it with you</a>.</p>
""", faqs=[
        ("Is it illegal to keep a resident savings account as an NRI?", "FEMA requires resident accounts of a person who becomes non-resident to be redesignated as NRO. Banks will ask you to convert once they learn of your status."),
        ("Can I keep my old account number?", "Many banks keep the same account number and only change the account type. Ask your bank."),
    ]),

    dict(slug="nre-nro-fcnr-fixed-deposits", cat="limits",
         seo="NRE vs NRO vs FCNR fixed deposits for NRIs: tax and repatriation (2026)",
         h1="NRE, NRO or FCNR deposit: which is right for you?",
         desc="How NRE, NRO and FCNR fixed deposits differ on tax, repatriation and currency risk, and which one suits money from abroad versus money earned in India.",
         read="6 min", body="""
<p>The three NRI deposit types look similar but are treated very differently for tax and for taking money out of India.</p>
<div class="table-wrap"><table><thead><tr><th></th><th>NRE FD</th><th>NRO FD</th><th>FCNR (B) FD</th></tr></thead><tbody>
<tr><td>Currency</td><td>Rupees</td><td>Rupees</td><td>Foreign currency (USD, GBP, EUR and others)</td></tr>
<tr><td>Money that can go in</td><td>Funds from abroad</td><td>Indian income and funds from abroad</td><td>Funds from abroad</td></tr>
<tr><td>Interest taxed in India?</td><td>No, while you are non-resident</td><td>Yes, TDS about 30% plus surcharge and cess</td><td>No, while you are non-resident</td></tr>
<tr><td>Repatriation</td><td>Free, no Form 145/146</td><td>Up to USD 1 million a year, with Form 145/146</td><td>Free, no Form 145/146</td></tr>
<tr><td>Currency risk</td><td>Yes</td><td>Yes</td><td>No</td></tr>
<tr><td>Minimum tenure</td><td>1 year</td><td>7 days</td><td>1 year (up to 5)</td></tr>
</tbody></table></div>
<h2>Which to choose</h2>
<ul><li><b>Money you earned abroad:</b> NRE or FCNR. Tax-free interest in India and easy to take back.</li><li><b>Rent, pension or sale proceeds in India:</b> these must go to NRO. Settle the tax and repatriate with Form 145/146, or move them to NRE (also with the forms). See <a href="{g:nro-to-nre-transfer}">NRO to NRE transfer</a>.</li><li><b>Worried about the rupee:</b> FCNR keeps you in your own currency.</li></ul>
<div class="note">NRE and FCNR interest may still be taxable in your country of residence. Check with your local adviser.</div>
""", faqs=[
        ("Is NRE FD interest tax-free?", "In India, yes, as long as you are a non-resident under FEMA and the Income-tax Act. Your country of residence may tax it."),
        ("Can I move an NRO FD to NRE?", "Yes, within the USD 1 million yearly limit, after tax is settled and with Form 145 and Form 146."),
    ]),

    dict(slug="tds-on-nro-fd-interest", cat="tax",
         seo="TDS on NRO FD interest for NRIs: 30% rate, DTAA and refunds (2026)",
         h1="TDS on NRO deposit interest: why banks deduct 30% and how to pay less",
         desc="Banks deduct tax at about 30% plus surcharge and cess on NRO interest. How a treaty rate can lower it, when you can get a refund, and what it means for repatriation.",
         read="5 min", body="""
<p>If you are an NRI, your bank deducts tax on NRO savings and FD interest at the non-resident rate: about <b>30% plus surcharge and 4% cess</b>. There is no ₹40,000 or ₹50,000 threshold as there is for residents. For many people, this is more tax than they actually owe.</p>
<h2>Three ways to pay less</h2>
<ol><li><b>Treaty (DTAA) rate.</b> Many treaties cap tax on interest at around 10% to 15%. Give your bank a Tax Residency Certificate, Form 10F and a declaration at the start of the year. See <a href="{g:dtaa-trc-form-10f-nri}">DTAA, TRC and Form 10F</a>.</li><li><b>Lower deduction certificate.</b> If your total Indian income is low, you can apply to the tax department for a certificate allowing lower or nil TDS.</li><li><b>Refund through your return.</b> If too much was deducted, file an Indian income tax return and claim it back. See <a href="{g:nri-tds-refund}">NRI TDS refunds</a>.</li></ol>
<h2>What it means when you send the money abroad</h2>
<p>Because TDS has already been deducted, the CA can usually certify in Form 146 that tax on the interest is settled. The Form 26AS showing the TDS is key evidence. If the bank applied a treaty rate, the CA checks your TRC and Form 10F too.</p>
<h2>Consider NRE or FCNR</h2>
<p>Money you brought from abroad does not need to sit in NRO. NRE and FCNR interest is tax-free in India while you are non-resident. Compare them in <a href="{g:nre-nro-fcnr-fixed-deposits}">NRE vs NRO vs FCNR</a>.</p>
""", faqs=[
        ("Why is TDS on my NRO FD so high?", "Banks must deduct tax on interest paid to non-residents at the rate in force, about 30% plus surcharge and cess, unless you give them treaty documents or a lower deduction certificate."),
        ("Can I claim the excess TDS back?", "Yes. File an Indian income tax return for the year; if your actual tax is lower than the TDS, the excess is refunded."),
    ]),

    dict(slug="nri-rental-income-tax-india", cat="tax",
         seo="NRI rental income in India: tax, TDS by tenant and repatriation (2026)",
         h1="Rent from Indian property as an NRI: tax, TDS and sending it abroad",
         desc="How rent paid to an NRI landlord is taxed, why tenants must deduct TDS, the 30% standard deduction, and how to repatriate rent with Form 145 and 146.",
         read="6 min", body="""
<p>Rent from a flat or shop in India is taxable in India even if you live abroad. The rules for NRI landlords are stricter than for residents, mostly because of TDS.</p>
<h2>The tenant must deduct TDS</h2>
<p>A tenant paying rent to a non-resident must deduct tax at about <b>30% plus surcharge and cess</b> on the full rent, whatever the amount. The tenant needs a TAN and must file a quarterly TDS return. Many tenants do not know this, which causes problems later. If your tenant is not deducting, see the FAQ below.</p>
<h2>How the tax is worked out</h2>
<ul><li>Start with the annual rent.</li><li>Subtract municipal property tax you actually paid.</li><li>Subtract a flat <b>30% standard deduction</b> for repairs and upkeep.</li><li>Subtract interest on a home loan for that property, if any.</li><li>The rest is added to your other Indian income and taxed at slab rates.</li></ul>
<p>Because TDS is on the gross rent but tax is on the net, many NRI landlords are owed a refund. File an Indian return to claim it. See <a href="{g:nri-tds-refund}">TDS refunds</a>, or apply for a lower TDS certificate in advance.</p>
<h2>Sending rent abroad</h2>
<p>Rent goes into your NRO account. You can send it abroad within the USD 1 million yearly limit with Form 145 and, above ₹5 lakh in the year, Form 146. Most landlords repatriate once or twice a year to save on fees. Details on our <a href="{p:repatriate/rental-income}">rental income page</a>.</p>
""", faqs=[
        ("My tenant does not deduct TDS. What should I do?", "The tax still has to be paid. You can pay it yourself as advance or self-assessment tax and show it in your return; the CA then certifies that tax is settled in Form 146. Ask the tenant to deduct going forward."),
        ("Can rent go directly to my NRE account?", "No. Indian rent must be credited to an NRO account. It can then be moved to NRE or abroad after tax, with Form 145 and 146."),
    ]),

    dict(slug="nri-capital-gains-tax-property", cat="property",
         seo="Capital gains tax for NRIs selling property in India (2026 rates)",
         h1="Capital gains tax when an NRI sells property in India (2026)",
         desc="Short and long-term gains, the 12.5% rate without indexation, surcharge and cess, how the gain is worked out, and why the buyer's TDS is often more than the tax you owe.",
         read="7 min", body="""
<p>When you sell property in India, the profit is taxed in India as a capital gain, whether you live in Dubai, London or Toronto. Here is how it works for NRIs at the time of writing.</p>
<h2>Short-term or long-term?</h2>
<ul><li><b>Long-term:</b> held for more than 24 months. Taxed at <b>12.5% without indexation</b> for sales on or after 23 July 2024, plus surcharge and 4% cess.</li><li><b>Short-term:</b> held for 24 months or less. Added to your income and taxed at slab rates.</li></ul>
<p>For inherited property, the previous owner's holding period counts too, so most inherited homes are long-term. See <a href="{g:sell-inherited-property-nri}">selling inherited property</a>.</p>
<div class="note">Residents who bought before 23 July 2024 can choose 20% with indexation instead of 12.5% without. That choice is not available to non-residents, so NRIs pay 12.5% without indexation.</div>
<h2>Working out the gain</h2>
<ol><li>Sale price (or the stamp duty value, if higher by more than the allowed margin)</li><li>Less: transfer costs such as brokerage and legal fees</li><li>Less: purchase cost and cost of improvements</li><li>= Capital gain</li></ol>
<h2>The buyer's TDS is on the sale price, not the gain</h2>
<p>The buyer must deduct TDS on the <b>full sale price</b> at the capital gains rate plus surcharge and cess. Since your actual tax is on the gain, you often overpay. Two fixes: get a <a href="{g:lower-tds-certificate-nri}">lower TDS certificate</a> before the sale, or claim a refund afterwards. More in <a href="{g:tds-on-nri-property-sale}">TDS on NRI property sale</a>.</p>
<h2>Reducing the tax</h2>
<p>Reinvesting the gain in another house in India, or in specified capital gains bonds, can reduce or remove the tax. See <a href="{g:save-tax-on-property-sale-nri}">how NRIs save tax on a property sale</a>.</p>
<h2>Then repatriate</h2>
<p>Once tax is settled, up to USD 1 million a year can go abroad with Form 145 and Form 146 ({price_complex} incl. GST with us). See <a href="{p:repatriate/property-sale-proceeds}">property sale proceeds</a>.</p>
""", faqs=[
        ("What is the LTCG tax rate for NRIs on property?", "12.5% without indexation for long-term gains on sales on or after 23 July 2024, plus surcharge (depending on income) and 4% cess."),
        ("Can NRIs use indexation?", "No. The option of 20% with indexation for property bought before 23 July 2024 is only for resident individuals and HUFs."),
        ("Why was so much TDS deducted on my sale?", "The buyer deducts TDS on the whole sale price, not just your gain. You can claim the excess back in your return or get a lower TDS certificate before the sale."),
    ]),

    dict(slug="save-tax-on-property-sale-nri", cat="property",
         seo="How NRIs save capital gains tax on property sale: house or bonds (2026)",
         h1="How NRIs can save capital gains tax on a property sale",
         desc="Reinvesting in a residential house in India or in capital gains bonds can reduce tax on a long-term gain. Limits, deadlines and how it affects repatriation.",
         read="6 min", body="""
<p>NRIs get the same main capital gains exemptions as residents. They are often overlooked because people assume the money is going abroad anyway. Sometimes a mix works best: reinvest part, repatriate the rest.</p>
<h2>Option 1: buy another residential house in India</h2>
<ul><li>Available on long-term gains from a residential house (and, under a separate rule, from other assets if you reinvest the whole sale proceeds).</li><li>Buy within 1 year before or 2 years after the sale, or construct within 3 years.</li><li>The exemption is capped at ₹10 crore of gain.</li><li>The new house is in India; it cannot be abroad.</li></ul>
<h2>Option 2: capital gains bonds</h2>
<ul><li>Invest up to ₹50 lakh in specified bonds (issued by bodies such as REC, PFC, IRFC) within 6 months of the sale.</li><li>Lock-in of 5 years. Interest is taxable.</li><li>Works for long-term gains on land or buildings.</li></ul>
<h2>Option 3: Capital Gains Account Scheme</h2>
<p>If you plan to buy or build a house but have not done so by the return filing date, park the gain in a Capital Gains Account Scheme deposit at a bank to keep the exemption open.</p>
<h2>How it affects repatriation</h2>
<p>Money reinvested in India stays in India for now. Later, when you sell the new house, the proceeds can be repatriated under the rules for that sale. Bond proceeds at maturity go to your NRO account and can be repatriated with Form 145/146.</p>
<div class="note">These sections were renumbered in the Income-tax Act, 2025; the CA applies the current provision in your computation. Conditions are strict, so plan before the sale, not after.</div>
<p>Want to compare reinvesting with repatriating? <a href="{get-started}">Send us the numbers</a> and our CA desk will lay out both.</p>
""", faqs=[
        ("Can an NRI claim exemption by buying a house abroad?", "No. The residential house exemption requires the new house to be in India."),
        ("How much can I put in capital gains bonds?", "Up to ₹50 lakh across the financial year of sale and the next, within 6 months of the sale date."),
    ]),

    dict(slug="nri-selling-property-to-nri", cat="property",
         seo="NRI buying from an NRI seller: TDS, TAN and Form 145/146 (2026)",
         h1="When the buyer is also an NRI: TDS rules for property deals between non-residents",
         desc="An NRI buyer must deduct TDS from an NRI seller at the non-resident rate, get a TAN and file TDS returns. What both sides need to do and how the seller repatriates.",
         read="5 min", body="""
<p>Buying a flat from an NRI is common, and so is getting the TDS wrong. The rules depend on the <b>seller's</b> status, not the buyer's.</p>
<h2>If the seller is an NRI</h2>
<ul><li>The buyer, resident or NRI, must deduct TDS at the non-resident capital gains rate (plus surcharge and cess) on the sale price, not the 1% that applies when buying from a resident.</li><li>The buyer needs a <b>TAN</b>, not just a PAN, and must deposit the TDS and file the quarterly TDS return for non-resident payments.</li><li>The buyer issues a TDS certificate to the seller.</li></ul>
<p>If the seller has a <a href="{g:lower-tds-certificate-nri}">lower TDS certificate</a>, the buyer deducts at that lower rate.</p>
<h2>If the buyer is the NRI and the seller is resident</h2>
<p>The usual 1% TDS on property above ₹50 lakh applies, and the buyer pays from NRE, NRO or FCNR funds or fresh money from abroad.</p>
<h2>Paying an NRI seller</h2>
<p>Pay into the seller's NRO account in India. The seller can then repatriate up to USD 1 million a year with Form 145 and Form 146. See <a href="{p:repatriate/property-sale-proceeds}">repatriating sale proceeds</a>.</p>
<h2>What goes wrong</h2>
<ul><li>Buyer deducts only 1%: the buyer is in default and the seller's Form 26AS is short.</li><li>Buyer uses PAN instead of TAN: the TDS does not reach the seller's records.</li><li>TDS deposited late: interest and fees for the buyer.</li></ul>
<p>We help both sides: TDS computation for the buyer, and Form 146 plus repatriation for the seller. <a href="{get-started}">Get a free check</a>.</p>
""", faqs=[
        ("Is TDS 1% when buying from an NRI?", "No. When the seller is non-resident, the buyer deducts at the non-resident capital gains rate plus surcharge and cess, unless the seller has a lower TDS certificate."),
        ("Does the buyer need a TAN?", "Yes. A buyer paying a non-resident must obtain a TAN to deposit TDS and file returns."),
    ]),

    dict(slug="nri-power-of-attorney-property-sale", cat="property",
         seo="Power of attorney for NRI property sale in India: how it works (2026)",
         h1="Selling property in India from abroad with a power of attorney",
         desc="How NRIs sell property in India without travelling: drafting a power of attorney, signing it abroad, adjudication and registration in India, and how the money comes back.",
         read="6 min", body="""
<p>You do not have to fly to India to sell a property. Most NRI sellers use a <b>power of attorney (POA)</b> to let a trusted person sign on their behalf.</p>
<h2>Step by step</h2>
<ol><li><b>Draft a specific POA</b> covering the property, the right to sign the sale deed, receive payment into your NRO account and deal with the registrar. A specific POA is safer than a general one.</li><li><b>Sign it abroad</b> before an Indian embassy or consulate, or before a local notary with an apostille (in Hague Convention countries).</li><li><b>Send the original to India.</b> It usually has to be stamped (adjudicated) in the state where the property is, within a set period after it arrives, often three months.</li><li><b>Register it if required.</b> Many states require a POA used for selling property to be registered.</li><li><b>Your attorney signs the sale deed</b> at the sub-registrar office.</li></ol>
<h2>Protect yourself</h2>
<ul><li>Payment should go only to your own NRO account, never the attorney's account.</li><li>Limit the POA to one property and one transaction, and revoke it after the sale.</li><li>Keep copies of every document; the CA needs them for Form 146.</li></ul>
<h2>Tax and repatriation</h2>
<p>The tax position is the same as if you signed yourself. The buyer deducts TDS, you settle any balance, and repatriate with Form 145 and Form 146. See <a href="{g:nri-capital-gains-tax-property}">capital gains for NRIs</a> and <a href="{p:repatriate/property-sale-proceeds}">repatriating sale proceeds</a>.</p>
<div class="note">Stamp duty, adjudication and registration rules differ by state. Check with a local property lawyer before signing.</div>
""", faqs=[
        ("Can my POA holder receive the sale money?", "It is safer to have the buyer pay directly into your NRO account. The POA can still sign the deed."),
        ("Does a POA signed abroad need an apostille?", "If signed before a foreign notary, yes, in countries that are part of the Hague Apostille Convention. Signing at an Indian consulate avoids this."),
    ]),

    dict(slug="nri-agricultural-land-sale", cat="property",
         seo="NRI selling agricultural land in India: rules, tax and repatriation",
         h1="Agricultural land and NRIs: inheriting, selling and repatriating",
         desc="NRIs cannot buy agricultural land but can inherit it. Who you can sell to, when the gain is taxable, and how the proceeds can be repatriated.",
         read="5 min", body="""
<p>Family farmland is one of the most common inheritances for NRIs, and one of the most confusing. The rules come from FEMA, state land laws and the Income-tax Act.</p>
<h2>What NRIs can and cannot do</h2>
<ul><li><b>Cannot buy</b> agricultural land, plantation property or farmhouses in India.</li><li><b>Can inherit</b> it from a person resident in India, or hold land bought while they were resident.</li><li><b>Can sell</b> it only to a person resident in India who is an Indian citizen.</li><li>Many states have their own restrictions on who may own farmland. Check state law before you agree a sale.</li></ul>
<h2>Is the gain taxable?</h2>
<p><b>Rural agricultural land</b> is not a capital asset under the Income-tax Act, so selling it is not taxed as a capital gain. Land within certain distances of a municipality (depending on population) is <b>urban agricultural land</b> and is taxed like other property. The CA checks this from the land records and census data.</p>
<h2>Repatriating the money</h2>
<p>Sale proceeds go to your NRO account. You can repatriate them within the USD 1 million yearly limit. Even when the gain is not taxable, the bank will want Form 145 and usually Form 146 to confirm the nature of the money. Our {price_complex} property package includes this.</p>
<p>Related: <a href="{g:sell-inherited-property-nri}">selling inherited property</a>, <a href="{g:repatriate-inheritance-nri}">inheritance and repatriation</a>.</p>
""", faqs=[
        ("Can an NRI sell agricultural land to another NRI?", "No. Agricultural land can only be sold to a person resident in India who is an Indian citizen."),
        ("Is sale of agricultural land taxable for NRIs?", "Not if it is rural agricultural land, which is not a capital asset. Urban agricultural land is taxed as a capital gain."),
    ]),

    dict(slug="nri-residential-status-days", cat="tax",
         seo="NRI residential status 2026: 182 days, 120 days and deemed resident",
         h1="Am I an NRI for tax? The day-count rules explained",
         desc="How the 182-day and 120-day tests decide whether you are resident, non-resident or RNOR for Indian tax, the deemed resident rule, and why it matters for remittances.",
         read="6 min", body="""
<p>Your tax status is decided by the number of days you spend in India, not by your passport or by FEMA. It affects what India taxes and how the CA fills Form 146.</p>
<h2>The basic tests (for a financial year, April to March)</h2>
<ul><li><b>Resident</b> if you are in India for <b>182 days or more</b>.</li><li>For an Indian citizen or person of Indian origin <b>visiting</b> India, a second test applies only if Indian income (excluding foreign sources) exceeds ₹15 lakh: then <b>120 days</b> in the year plus 365 days in the previous four years makes you resident (RNOR).</li><li>Otherwise you are a <b>non-resident</b>.</li></ul>
<h2>Deemed resident</h2>
<p>An Indian citizen with Indian income above ₹15 lakh who is not liable to tax in any other country (for example, because they live in a no-tax country) can be treated as resident (RNOR). This catches some people in the Gulf with large Indian incomes.</p>
<h2>RNOR: the middle status</h2>
<p>Resident but Not Ordinarily Resident is common in the first years after returning to India. Foreign income is mostly not taxed in India during RNOR. See <a href="{g:returning-nri-repatriation}">returning to India</a>.</p>
<h2>Why it matters for Form 146</h2>
<p>Form 146 certifies the tax position of the person receiving the money. If you are non-resident, Indian-source income is taxed and treaty benefits may apply. Getting status wrong can mean the wrong rate. Keep your passport stamps or travel history handy.</p>
<div class="note">FEMA status (NRI for banking) uses a different test based on your intention to stay abroad. You can be NRI under FEMA and resident for tax in the same year, especially in the year you move.</div>
""", faqs=[
        ("How many days can an NRI stay in India?", "Generally under 182 days in a financial year to remain non-resident; under 120 days if your Indian income exceeds ₹15 lakh."),
        ("What is a deemed resident?", "An Indian citizen with Indian income above ₹15 lakh who is not taxable in any other country. They are treated as resident but not ordinarily resident."),
    ]),

    dict(slug="returning-nri-repatriation", cat="limits",
         seo="Returning NRI: accounts, RNOR and money abroad when you move back",
         h1="Moving back to India: what happens to your NRI accounts and money abroad",
         desc="A checklist for returning NRIs: redesignating NRE and NRO accounts, the RFC account, RNOR tax status, keeping overseas assets and moving money in either direction.",
         read="6 min", body="""
<p>Returning to India is mostly about paperwork in the right order. Here is what changes for your accounts and your money.</p>
<h2>Your Indian accounts</h2>
<ul><li><b>NRE and NRO</b> accounts must be redesignated as resident accounts once you return for good.</li><li><b>FCNR deposits</b> can run to maturity, then move to a resident or RFC account.</li><li><b>RFC (Resident Foreign Currency) account:</b> you can move NRE/FCNR balances and money from abroad here and keep it in foreign currency, freely usable abroad.</li></ul>
<h2>Assets you hold abroad</h2>
<p>Under FEMA, assets you acquired abroad while non-resident (bank accounts, property, shares, pensions) can be kept, and income from them can stay abroad. You do not need to bring everything back.</p>
<h2>Your tax status</h2>
<p>Many returning NRIs are <b>RNOR</b> for up to two or three years, which keeps most foreign income out of the Indian tax net. Plan the timing of large foreign income, such as selling foreign property, around this. See <a href="{g:nri-residential-status-days}">residential status</a>.</p>
<h2>Sending money abroad after you return</h2>
<p>Once resident, you remit under the Liberalised Remittance Scheme (USD 2,50,000 a year) instead of the NRO USD 1 million facility, and TCS may apply. See <a href="{g:lrs-vs-nro-usd-1-million-limit}">LRS vs NRO limit</a>.</p>
<h2>Before you move: a tip</h2>
<p>If you have large NRO balances, consider repatriating them while you are still non-resident. Afterwards the money falls under LRS limits. <a href="{get-started}">We can plan this with you</a>.</p>
""", faqs=[
        ("Do I have to close my foreign bank account when I return to India?", "No. Accounts and assets acquired while non-resident can be kept under FEMA. Report them in your Indian return once you are resident and ordinarily resident."),
        ("What is an RFC account?", "A Resident Foreign Currency account for returning NRIs to hold foreign currency in India, free of repatriation limits."),
    ]),

    dict(slug="nri-income-tax-return-india", cat="tax",
         seo="Do NRIs need to file an income tax return in India? (2026)",
         h1="Do NRIs need to file an Indian income tax return?",
         desc="When an NRI must file a return in India, why filing even when not required gets you refunds and smoother remittances, and which documents to keep.",
         read="5 min", body="""
<p>Many NRIs assume TDS settles everything. Often it does not, and filing a return is how you get excess tax back.</p>
<h2>You must file if</h2>
<ul><li>Your total Indian income (rent, interest, capital gains, etc.) is above the basic exemption limit for the year, or</li><li>You had a capital gain on property or shares, even if TDS was deducted, or</li><li>You want to claim a refund or carry forward a loss.</li></ul>
<h2>You should file even if not required when</h2>
<ul><li>TDS on NRO interest or rent was more than your actual tax (common)</li><li>A buyer deducted TDS on the whole sale price of your property</li><li>You plan large remittances: a clean tax record makes Form 146 straightforward</li></ul>
<h2>What you need</h2>
<ul><li>Form 26AS and AIS from the e-filing portal</li><li>TDS certificates from banks, tenants and buyers</li><li>Sale and purchase deeds for capital gains</li><li>Days in India for the year, to confirm status</li><li>TRC and Form 10F, if claiming a treaty rate</li></ul>
<h2>Deadline</h2>
<p>For most individuals, 31 July after the end of the financial year. Late returns are possible within set time limits, with a fee.</p>
<p>See also <a href="{g:nri-tds-refund}">NRI TDS refunds</a>. We work with CAs who file NRI returns; <a href="{get-started}">ask us</a>.</p>
""", faqs=[
        ("Is filing a return mandatory for NRIs with only NRE interest?", "No. NRE interest is tax-free in India for non-residents. If that is your only Indian income, filing is generally not required."),
        ("Can I file my Indian return from abroad?", "Yes. Returns are filed online. You need your PAN login and to e-verify, which can be done with a net banking login, Aadhaar OTP or by post."),
    ]),

    dict(slug="send-money-abroad-for-education-lrs", cat="limits",
         seo="Sending money abroad for education from India: LRS, TCS and forms (2026)",
         h1="Sending money abroad for a child's education: LRS, TCS and paperwork",
         desc="Parents in India paying fees and living costs abroad: the LRS limit, how TCS works on education remittances, loan-funded payments, and when Form 145/146 is needed.",
         read="5 min", body="""
<p>This guide is for <b>residents of India</b> paying a child's university fees or living costs abroad. NRIs sending their own money should read <a href="{g:lrs-vs-nro-usd-1-million-limit}">LRS vs the NRO limit</a> instead.</p>
<h2>The limit</h2>
<p>Under the Liberalised Remittance Scheme (LRS), each resident individual can send up to <b>USD 2,50,000 per financial year</b>. Both parents can use their own limits.</p>
<h2>TCS (tax collected at source)</h2>
<ul><li>The bank collects TCS on education remittances above a yearly threshold (₹10 lakh at the time of writing), at a lower rate than for other purposes.</li><li>If the payment is funded by an education loan from a financial institution, TCS is usually nil.</li><li>TCS is not an extra cost: it is credited against your income tax, and refunded if you owe less.</li></ul>
<div class="note">TCS rates and thresholds change in most budgets. Ask your bank for the current rate before sending.</div>
<h2>Is Form 145 / 146 needed?</h2>
<p>Usually not. Education remittances are on the list of payments that do not need Form 145 and Form 146. The bank still needs Form A2 with the education purpose code, the university's fee letter and your PAN.</p>
<h2>Tips</h2>
<ul><li>Pay fees directly to the university's account where possible.</li><li>Keep the admission and fee letters for your records.</li><li>Living expenses sent to the student's own account abroad are also allowed under LRS.</li></ul>
<p>Need help with the bank's paperwork? <a href="{get-started}">Ask us</a>.</p>
""", faqs=[
        ("Is TCS charged on education fees paid abroad?", "Above a yearly threshold, yes, at a reduced rate, and nil where the payment is funded by an education loan. TCS can be adjusted against your income tax."),
        ("Do I need 15CA/15CB (Form 145/146) for education fees?", "Usually not. Education is among the purposes exempt from the forms, but your bank still needs Form A2 and supporting documents."),
    ]),

    dict(slug="nri-send-money-to-family-abroad", cat="limits",
         seo="NRI sending money from India to family abroad: rules and forms",
         h1="Can an NRI send money from India to family abroad?",
         desc="NRIs can remit NRO money for family maintenance, to a spouse or child abroad, or gift it. What the rules allow, how the forms differ from repatriating to your own account, and tax points.",
         read="5 min", body="""
<p>Repatriation usually means moving your own money to your own account abroad. But many NRIs want to send money from India straight to a parent, child or spouse abroad. That is possible, with a few differences.</p>
<h2>What is allowed</h2>
<ul><li>From NRO balances, within the USD 1 million yearly facility, for purposes including family maintenance and gifts to relatives abroad.</li><li>From NRE balances, freely, to any account.</li></ul>
<h2>What the bank will want</h2>
<ul><li>Form 145 and, for taxable money above the threshold, Form 146, with the beneficiary shown as the family member</li><li>Form A2 with the right purpose code (family maintenance or gift)</li><li>Proof of relationship, if the bank asks</li></ul>
<h2>Tax points</h2>
<ul><li>A gift from you to a relative is not taxed in India for the receiver if it meets the "relative" definition. The source money (rent, sale proceeds) must still have had its tax settled.</li><li>The receiving country may have its own gift reporting rules. In the US, for example, large foreign gifts are reported but not usually taxed for the receiver.</li></ul>
<p>Simplest route: repatriate to your own overseas account first, then pay family from there. But direct payment works too. <a href="{get-started}">Tell us your plan</a> and we will set up the forms to match.</p>
""", faqs=[
        ("Can I send NRO money directly to my child's account abroad?", "Yes, within the USD 1 million yearly limit, with Form 145, Form 146 where needed, and Form A2 with the right purpose code."),
        ("Is it cheaper to repatriate to my own account first?", "Costs are similar. Sending to your own account first is simpler on paperwork; direct payment avoids a second transfer abroad."),
    ]),
]

BATCH3_COMPLEX = {"nri-capital-gains-tax-property", "save-tax-on-property-sale-nri", "nri-selling-property-to-nri",
                  "nri-power-of-attorney-property-sale", "nri-agricultural-land-sale"}
