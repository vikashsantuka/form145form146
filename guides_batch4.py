"""Guide pages added 20 Dec 2026 (batch 4): residents and businesses paying abroad.

Same format as guides_more.py. Wider audience than NRIs: anyone in India paying someone abroad.
Educational wording; where tax treatment depends on facts, say a CA confirms it.
"""

BATCH4_CATEGORY = ("business", "Residents and businesses paying abroad",
                   "Paying a foreign vendor, consultant, software company or lender from India, and when Form 145/146 applies.")

BATCH4_GUIDES = [
    dict(slug="form-145-146-payment-to-foreign-vendor", cat="business",
         seo="Form 145/146 (15CA/15CB) for payment to a foreign vendor or consultant",
         h1="Paying a foreign vendor or consultant: do you need Form 145 and Form 146?",
         desc="Indian businesses and freelancers paying someone abroad for services: when the bank asks for Form 145/146, what tax applies, and how to get it done in a day or two.",
         read="5 min", body="""
<p>If your business in India pays a company or person abroad for a service, the bank will usually ask for <b>Form 145</b> (old 15CA) and often <b>Form 146</b> (old 15CB) before it sends the money. The reason is simple: the payment may be income for the foreign party that is taxable in India, and the bank must not send it until the tax position is declared.</p>
<h2>Payments where banks usually ask for the forms</h2>
<ul><li>Consultancy, design, marketing, legal or technical services from abroad</li><li>Commission to a foreign agent</li><li>Interest on a loan from abroad</li><li>Royalty or licence fees for brands, content or technology</li><li>Freelancers in India paying overseas sub-contractors</li></ul>
<p>Payments for <b>importing goods</b> are on the list of remittances that do not need Form 145/146; the bank works from the import documents instead.</p>
<h2>What the CA checks for Form 146</h2>
<ol><li>Is the payment taxable in India at all? Many services delivered entirely abroad are not.</li><li>If it is, the rate: under the Income-tax Act, or the lower treaty (DTAA) rate if the vendor gives a Tax Residency Certificate and Form 10F (now Form 41).</li><li>Whether tax was deducted before paying, and the amount to remit after tax.</li></ol>
<h2>Documents to keep ready</h2>
<ul><li>Invoice and contract or purchase order</li><li>Vendor's country, address and bank details</li><li>Vendor's Tax Residency Certificate and Form 10F, if a treaty rate is claimed</li><li>Your PAN and TAN (if tax is deducted)</li></ul>
<p>Form 146 is needed when the payment is taxable and over \u20b95 lakh in the year; below that, Form 145 alone usually does. We file Form 145 free and issue Form 146 from {price_std} incl. GST. <a href="{get-started}">Send us the invoice</a> and we tell you what your bank needs the same day.</p>
""", faqs=[
        ("Do I need Form 145/146 to pay a foreign freelancer?", "Usually yes, if the payment is for a service and could be taxable in India. If it is not taxable, a short Form 145 declaration may be enough. A CA confirms which applies."),
        ("Is Form 146 needed for import of goods?", "No. Payments for imports are on the list of remittances that do not need Form 145/146. The bank asks for import documents instead."),
        ("Can a treaty (DTAA) rate reduce the tax?", "Yes, if the vendor gives a Tax Residency Certificate and Form 10F (Form 41 under the new rules). The CA applies the lower of the Act rate and the treaty rate."),
    ]),

    dict(slug="form-145-146-software-saas-payment", cat="business",
         seo="Form 145/146 (15CA/15CB) for foreign software and SaaS payments",
         h1="Paying for foreign software or SaaS: is Form 145/146 needed?",
         desc="Paying a foreign software company by wire transfer and the bank wants 15CA/15CB? How software payments are treated now, and why a short Form 145 is often enough.",
         read="4 min", body="""
<p>Card payments for subscriptions rarely trigger paperwork. Larger annual licences paid by <b>wire transfer</b> from a business account often do: the bank asks for Form 145 (old 15CA) and sometimes Form 146 (old 15CB).</p>
<h2>Is a software payment taxable in India?</h2>
<p>Since the Supreme Court's 2021 decision in <i>Engineering Analysis</i>, payments for off-the-shelf software licences are generally <b>not treated as royalty</b>, so they are often not taxable in India for the foreign seller. In that case a short Form 145 declaration is usually what the bank needs, sometimes backed by a Form 146 that records why no tax is due.</p>
<p>It is different when the payment is really for a service, such as customisation, implementation or support. That part may be taxable, and Form 146 then sets out the rate.</p>
<h2>What to send your CA</h2>
<ul><li>Invoice and licence or subscription agreement</li><li>What you actually get: a licence, a hosted service, or work done for you</li><li>The vendor's country and, if available, Tax Residency Certificate</li></ul>
<p>Each case turns on the contract, so have a CA look at it once and reuse the reasoning for renewals. <a href="{get-started}">Send us the invoice</a> for a free check. Form 145 is free; Form 146 from {price_std}.</p>
""", faqs=[
        ("Is a SaaS subscription royalty?", "Generally not, after the Supreme Court's 2021 Engineering Analysis ruling, for standard software licences and subscriptions. Payments that are really for services can still be taxable. A CA confirms it from the contract."),
        ("Why is my bank asking for 15CA for a software invoice?", "Banks must collect Form 145 for most payments abroad that are not on the exempt list. If the payment is not taxable, it is usually the short version."),
    ]),

    dict(slug="form-145-146-loan-repayment-abroad", cat="business",
         seo="Form 145/146 (15CA/15CB) for repaying a loan abroad from India",
         h1="Repaying a loan abroad from India: Form 145, Form 146 and what the bank needs",
         desc="Repaying an overseas loan, or a loan taken while you lived abroad: why the bank asks for Form 145/146, how principal and interest are treated, and the documents to keep ready.",
         read="4 min", body="""
<p>A common case: you studied or worked abroad, took a loan there, moved back to India, and now need to keep repaying it from your Indian account. Your bank asks for Form 145 and Form 146 before sending the money.</p>
<h2>Principal and interest are treated differently</h2>
<ul><li><b>Principal</b> is your own money going back. It is not income for the lender, so it is not taxable in India.</li><li><b>Interest</b> can be income for the foreign lender. Whether India can tax it depends on the facts and the tax treaty.</li></ul>
<p>Because the bank cannot judge this itself, it asks for Form 145 and often a Form 146 from a CA that sets out the split and the tax position. Personal remittances by residents for repaying a loan may also count towards your <a href="{g:lrs-vs-nro-usd-1-million-limit}">LRS limit of USD 250,000</a> a year.</p>
<h2>Documents to keep ready</h2>
<ul><li>Loan agreement and the latest statement showing principal and interest due</li><li>Lender's name, address and bank details abroad</li><li>Proof of how the loan was used, if the bank asks</li><li>Your PAN and bank statement</li></ul>
<p>If the overseas account you used is closed, the lender may give you a payment link or another account. Make sure the beneficiary on Form A2 matches the one on Form 145/146. <a href="{get-started}">Send us your statement</a> and we will tell you exactly what your bank needs. Form 145 free; Form 146 from {price_std}.</p>
""", faqs=[
        ("Is loan principal repayment taxable?", "No. Repaying principal is not income for the lender. Interest may be, depending on the treaty, which is why banks ask for Form 145/146."),
        ("Does repaying a foreign loan count under LRS?", "For resident individuals, personal remittances generally count towards the USD 250,000 a year LRS limit. Your bank will ask for the LRS declaration with Form A2."),
    ]),

    dict(slug="sending-gift-to-relative-abroad-from-india", cat="business",
         seo="Sending a gift to a relative abroad from India: LRS, Form A2, 15CA rules",
         h1="Sending money as a gift to a relative abroad from India",
         desc="Residents can gift money to family abroad under LRS. When you need only Form A2, when banks ask for Form 145, TCS above \u20b910 lakh, and the limits that apply.",
         read="4 min", body="""
<p>Parents in India often send money to children studying or working abroad. For a resident individual, this is a personal remittance under the <b>Liberalised Remittance Scheme (LRS)</b>, up to USD 250,000 a financial year.</p>
<h2>What the bank needs</h2>
<ul><li><b>Form A2</b> with the purpose "gift" or "maintenance of close relatives"</li><li>Your PAN and the LRS declaration</li><li>Beneficiary details abroad</li></ul>
<p>Gifts and family maintenance are on the list of remittances that normally do <b>not</b> need Form 145/146. Some branches still ask for the short Form 145; it takes a few minutes and we file it free.</p>
<h2>Tax collected at source (TCS)</h2>
<p>Banks collect TCS on LRS remittances above \u20b910 lakh in a financial year (education funded by a loan and some medical cases are treated differently). TCS is not an extra tax: you claim it back against your income tax or as a refund. Check the current rate with your bank before you send, as it has changed several times.</p>
<h2>Sending from an NRO account instead?</h2>
<p>If the money is in an NRO account (for example, an NRI parent), it is a repatriation, not LRS, and Form 145/146 usually applies. See <a href="{g:gift-from-parents-to-nri}">gifts from parents to NRIs</a>.</p>
""", faqs=[
        ("How much can I gift to my son abroad?", "A resident individual can remit up to USD 250,000 a financial year under LRS, including gifts. TCS applies above \u20b910 lakh."),
        ("Do I need 15CA/15CB to send a gift abroad?", "Usually not. Gifts and maintenance of close relatives are on the exempt list. Some banks still ask for the short Form 145, which we file free."),
    ]),
]
