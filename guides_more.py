"""Guide pages added 30 Nov 2026 (SEO content hub, batch 2).

Each guide: slug, h1, desc, read, cat, seo (title tag), body (HTML), faqs [(q, a)].
Placeholders in body/answers: {get-started}, {pricing}, {g:<guide-slug>} (link to a guide), {p:<page-slug>} (link to any page).
Keep wording educational; no new hard claims (proof sits with the CA partner).
"""

MORE_GUIDES = [
    dict(slug="lrs-vs-nro-usd-1-million-limit", cat="limits",
         seo="LRS USD 250,000 vs NRO USD 1 million limit: which applies to you",
         h1="LRS vs the NRO USD 1 million limit: which one applies to you?",
         desc="Residents send money abroad under LRS (USD 2,50,000 a year). NRIs repatriate NRO money under a separate USD 1 million facility. How the two limits differ and where Form 145/146 fits.",
         read="6 min", body="""
<p>Two different limits get mixed up all the time. One is for <b>people living in India</b> who want to send money out. The other is for <b>NRIs and OCI holders</b> taking their own Indian money abroad. Using the wrong one is a common reason a bank pushes back on a request.</p>
<h2>The two limits side by side</h2>
<div class="table-wrap"><table><thead><tr><th></th><th>Liberalised Remittance Scheme (LRS)</th><th>NRO repatriation facility</th></tr></thead><tbody>
<tr><td>Who uses it</td><td>Resident individuals in India</td><td>NRIs and OCI / PIO cardholders</td></tr>
<tr><td>Limit</td><td>USD 2,50,000 per financial year</td><td>USD 1 million per financial year</td></tr>
<tr><td>Source of money</td><td>Any of the resident's own funds</td><td>Balances in NRO accounts (sale proceeds, inheritance, savings, deposits)</td></tr>
<tr><td>Typical uses</td><td>Education, travel, gifts, investing abroad, supporting relatives</td><td>Moving NRO money to an overseas account or to an NRE account</td></tr>
<tr><td>Tax collected at source (TCS)</td><td>Yes, above a yearly threshold, at a rate that depends on the purpose</td><td>No TCS. Tax on the underlying income must already be settled</td></tr>
<tr><td>Form 145 / 146</td><td>Often not needed: many LRS purposes are on the exempt list</td><td>Usually needed for taxable money above ₹5 lakh in the year</td></tr>
</tbody></table></div>
<h2>Which one am I under?</h2>
<p>It depends on your residential status under FEMA, not on your passport. If you have moved abroad for work or to settle, you are usually an NRI from the day you leave, and your Indian savings account should have been converted to NRO. From then on, money going out is NRO repatriation, not LRS.</p>
<p>If you are still living in India and sending money to a child studying abroad or buying property overseas, you are under LRS. The bank collects TCS, which you can adjust against your income tax.</p>
<h2>Can both apply in the same family?</h2>
<p>Yes, and this is useful. A resident parent can gift money to an NRI child under LRS, and the NRI child can repatriate their own NRO balance under the USD 1 million facility. The two limits are separate. See <a href="{g:gift-from-parents-to-nri}">gifts from parents to an NRI child</a>.</p>
<h2>What counts toward USD 1 million</h2>
<ul><li>NRO to overseas transfers</li><li>NRO to NRE transfers</li><li>All banks combined, for the April to March year</li></ul>
<p>NRE and FCNR money is freely repatriable and does not count. Read the full explainer on the <a href="{g:usd-1-million-repatriation-limit}">USD 1 million limit</a>.</p>
<h2>Where Form 145 and Form 146 fit</h2>
<p>Under the NRO facility, the bank wants proof that Indian tax on the money is settled before it leaves. That is what <a href="{p:form-146}">Form 146</a> (the CA certificate) and <a href="{p:form-145}">Form 145</a> (your declaration) do. Under LRS, many purposes are exempt from the forms, but the bank still collects TCS where it applies.</p>
""", faqs=[
        ("Is the USD 1 million limit part of LRS?", "No. LRS (USD 2,50,000 a year) is for residents of India. The USD 1 million facility is a separate permission for NRIs and OCI holders to remit NRO balances."),
        ("Does TCS apply when an NRI repatriates NRO money?", "No. TCS is collected on LRS remittances by residents. For NRO repatriation, the bank instead asks for Form 145 and, for taxable amounts, Form 146 to confirm the tax is settled."),
        ("Can I send more than USD 1 million in a year?", "Not from NRO balances without specific approval. Most people plan larger amounts across two financial years, for example part in March and part in April."),
    ]),

    dict(slug="documents-required-form-145-146", cat="basics",
         seo="Documents required for Form 145 and Form 146 (15CA/15CB): checklist 2026",
         h1="Documents required for Form 145 and Form 146: a checklist by purpose",
         desc="The documents a CA and your bank need for Form 145 and Form 146 (formerly 15CA/15CB): common papers for everyone, then property sale, rent, inheritance, deposits, shares and gifts.",
         read="6 min", body="""
<p>Most delays in a remittance are not about tax. They are about a missing paper. Use this checklist before you start, and the whole process usually takes a day or two instead of weeks.</p>
<h2>Everyone needs</h2>
<ul class="ticks">
<li>PAN card (and your login to the income tax e-filing portal, for Form 145)</li>
<li>Passport, with visa or OCI card</li>
<li>NRO account statement covering the money being sent</li>
<li>Form 26AS and Annual Information Statement (AIS) from the e-filing portal, showing the TDS already deducted</li>
<li>Overseas bank details: account name (must be yours for repatriation), number, SWIFT/BIC, bank address</li>
<li>Your bank's remittance request letter and Form A2, if it uses one</li>
</ul>
<h2>Extra papers by purpose</h2>
<div class="table-wrap"><table><thead><tr><th>Where the money came from</th><th>Add these</th></tr></thead><tbody>
<tr><td>Sale of property</td><td>Sale deed, purchase deed (or inheritance papers), proof of cost of improvement, TDS certificate from the buyer, capital gains working, lower TDS certificate if you had one</td></tr>
<tr><td>Rent</td><td>Rent agreement, TDS certificates from the tenant, municipal tax receipts if you claim them</td></tr>
<tr><td>Inheritance</td><td>Death certificate, will and probate or succession / legal heir certificate, statement showing assets moved to you</td></tr>
<tr><td>NRO fixed deposits and interest</td><td>FD advices or maturity statement, interest certificate with TDS</td></tr>
<tr><td>Shares and mutual funds</td><td>Contract notes or capital gains statement from the broker / registrar, demat holding statement</td></tr>
<tr><td>Gift from a relative</td><td>Gift deed or letter, donor's bank statement showing the transfer, proof of relationship</td></tr>
<tr><td>Pension or provident fund</td><td>Pension payment order or credit statement, EPF / PPF closure statement</td></tr>
</tbody></table></div>
<h2>If you want a lower treaty (DTAA) rate</h2>
<ul><li>Tax Residency Certificate (TRC) from the tax authority of your country of residence, for the relevant year</li><li>Form 10F, filed online on the e-filing portal</li><li>A short declaration that you have no permanent establishment in India (for business income)</li></ul>
<p>More on this in our <a href="{g:dtaa-trc-form-10f-nri}">DTAA, TRC and Form 10F guide</a>.</p>
<h2>Common gaps we see</h2>
<ul><li>Old purchase deed missing for a property bought decades ago. A certified copy from the sub-registrar office works.</li><li>TDS deducted by the buyer but not deposited, so it does not appear in Form 26AS. The buyer must fix this first.</li><li>Overseas account in a joint name with someone who is not on the Indian account. Banks may ask for an explanation.</li></ul>
<p>Not sure what applies to you? <a href="{get-started}">Send us the purpose and amount</a> and we will send back the exact list for your case and your bank, free.</p>
""", faqs=[
        ("Can I file Form 145 and Form 146 without the original sale deed?", "A certified copy from the sub-registrar office or a notarised copy is normally accepted. The CA needs it to work out the capital gain."),
        ("Do I need a TRC for Form 146?", "Only if you want a lower tax rate under a tax treaty (DTAA). Without a TRC and Form 10F, the CA applies the rate under Indian law."),
        ("How recent must the bank statement be?", "It should cover the period in which the money was credited, up to a date close to the remittance. Banks usually want a statement less than a month old."),
    ]),

    dict(slug="dtaa-trc-form-10f-nri", cat="tax",
         seo="DTAA for NRIs: TRC and Form 10F to cut tax on remittances (2026)",
         h1="DTAA, TRC and Form 10F: how NRIs pay less tax on money sent abroad",
         desc="How a Double Taxation Avoidance Agreement can lower Indian tax on interest, dividends and fees, what a Tax Residency Certificate and Form 10F are, and how the CA applies the treaty rate in Form 146.",
         read="7 min", body="""
<p>India has tax treaties, called Double Taxation Avoidance Agreements (DTAA), with more than 90 countries. For an NRI, a treaty can mean a lower Indian tax rate on some income, and it makes sure the same income is not fully taxed twice. The CA records the treaty position in Form 146.</p>
<h2>Where a treaty helps most</h2>
<ul>
<li><b>Interest on NRO deposits.</b> Under Indian law, banks deduct tax at about 30% plus surcharge and cess. Many treaties cap tax on interest at a lower rate, often in the range of 10% to 15%.</li>
<li><b>Dividends.</b> Treaty rates are often lower than the domestic rate for non-residents.</li>
<li><b>Fees for services, royalties.</b> Relevant for freelancers and businesses receiving or paying cross-border fees.</li>
</ul>
<h2>Where a treaty usually does not help</h2>
<ul>
<li><b>Gains from selling property in India.</b> Treaties almost always let India tax gains on Indian land and buildings. Plan with the <a href="{g:tds-on-nri-property-sale}">TDS on property sale</a> and <a href="{g:lower-tds-certificate-nri}">lower TDS certificate</a> guides instead.</li>
<li><b>Rent from Indian property.</b> Also taxable in India under the treaties.</li>
</ul>
<h2>What you need to claim it</h2>
<ol>
<li><b>Tax Residency Certificate (TRC)</b> from your country of residence, for the period of the income. In the US this is Form 6166 from the IRS; in the UK, a certificate of residence from HMRC; in the UAE, a tax residency certificate from the Federal Tax Authority. Other countries have their own versions.</li>
<li><b>Form 10F</b>, filed electronically from your PAN login on the income tax e-filing portal, giving details the TRC may not contain.</li>
<li><b>No-PE declaration</b>, for business income: a short statement that you have no permanent establishment in India.</li>
</ol>
<h2>How it shows up in Form 146</h2>
<p>The CA compares the rate under Indian law with the treaty rate and applies the lower one, quoting the treaty article. If the bank already deducted more tax than the treaty rate, you can claim the excess back in your Indian income tax return. See <a href="{g:nri-tds-refund}">getting a refund of excess TDS</a>.</p>
<div class="note">Treaty rates and conditions differ by country and type of income, and some treaties have extra tests (for example on who is the beneficial owner). The CA checks the treaty that applies to you before using a lower rate.</div>
<h2>Will I still pay tax abroad?</h2>
<p>Usually you report the income in your country of residence too, and claim a credit there for the Indian tax paid. Form 146 and your TDS certificates are the evidence your overseas tax adviser will ask for.</p>
""", faqs=[
        ("What is a TRC?", "A Tax Residency Certificate is issued by the tax authority of the country where you live, confirming you are tax resident there for a period. It is required to claim a DTAA rate in India."),
        ("Is Form 10F filed online?", "Yes. Form 10F is filed electronically on the income tax e-filing portal from your PAN login. We can guide you through it."),
        ("Does DTAA reduce tax on my property sale?", "Usually not. Most treaties let India tax gains from immovable property in India. A lower TDS certificate is the better tool for property sales."),
    ]),

    dict(slug="sell-inherited-property-nri", cat="property",
         seo="NRI selling inherited property in India: tax, TDS and repatriation (2026)",
         h1="Selling inherited property in India as an NRI: tax, TDS and getting the money out",
         desc="How capital gains are worked out on inherited property, how holding period and cost carry over, what the buyer deducts as TDS, and how to repatriate the proceeds with Form 145 and 146.",
         read="8 min", body="""
<p>Inheriting a flat or a plot is not taxed in India. Selling it is. The good news is that the law treats you as stepping into the previous owner's shoes, which usually makes the gain long-term and the tax lower than people expect.</p>
<h2>Step 1: settle the title</h2>
<p>Before a buyer will register the sale, the property must be in your name. That means a will with probate (where required), a succession certificate or a legal heir certificate, followed by mutation in the municipal and land records. If there are several heirs, either all of them sign the sale or the others release their share to you.</p>
<p>NRIs and OCI holders can inherit any property, including agricultural land. Agricultural land, plantations and farmhouses can be sold only to a person resident in India who is an Indian citizen.</p>
<h2>Step 2: work out the capital gain</h2>
<ul>
<li><b>Cost:</b> the previous owner's cost of purchase, plus any improvement costs. If the property was bought before 1 April 2001, the fair market value on that date can be used as the cost (a registered valuer's report helps).</li>
<li><b>Holding period:</b> counts from when the previous owner acquired it. In most inheritances the property has been held more than two years, so the gain is long-term.</li>
<li><b>Rate:</b> long-term gains on property are taxed at 12.5% for NRIs, plus surcharge and cess, without indexation for sales after 23 July 2024.</li>
</ul>
<p>Exemptions for reinvesting in another house in India or in specified bonds are available to NRIs too, within their limits and time windows.</p>
<h2>Step 3: deal with TDS before the sale</h2>
<p>Because you are an NRI, the buyer must deduct tax at source. Without a certificate from the tax officer, buyers often deduct on the whole sale price, which can lock up a large sum until you file a return. A <a href="{g:lower-tds-certificate-nri}">lower TDS certificate</a> obtained before registration avoids this. Details in <a href="{g:tds-on-nri-property-sale}">TDS on NRI property sale</a>.</p>
<h2>Step 4: receive the money in your NRO account</h2>
<p>Ask the buyer to pay into your NRO account. Keep the sale deed, payment trail and TDS certificates together. These are exactly what the bank and CA will ask for.</p>
<h2>Step 5: repatriate</h2>
<p>Proceeds of inherited property can be sent abroad from NRO within the <a href="{g:usd-1-million-repatriation-limit}">USD 1 million per financial year</a> limit, with documents showing the inheritance and the sale. You will need:</p>
<ul class="ticks"><li>Form 146 from a CA certifying the capital gain and tax paid</li><li>Form 145 filed on the portal</li><li>Inheritance papers, sale deed, TDS certificates</li><li>Your bank's request letter / Form A2</li></ul>
<p>Our fee for property and inheritance cases is {price_complex} incl. GST for Form 146 with the bank paperwork; Form 145 is free. <a href="{get-started}">Start with a free check</a>.</p>
""", faqs=[
        ("Is inheritance taxable for NRIs in India?", "No. Receiving property or money by inheritance is not taxed in India. Tax applies to income from it afterwards and to gains when you sell it."),
        ("Whose purchase date counts for inherited property?", "The previous owner's. The holding period and cost of acquisition of the previous owner carry over to you, so most inherited property sales are long-term."),
        ("Can I repatriate the sale proceeds of inherited property?", "Yes, from your NRO account within USD 1 million per financial year, with Form 145, Form 146 and the inheritance and sale documents."),
    ]),

    dict(slug="nri-shares-mutual-funds-repatriation", cat="tax",
         seo="NRI selling shares and mutual funds in India: tax and repatriation 2026",
         h1="Selling shares and mutual funds as an NRI: capital gains tax and repatriation",
         desc="How NRIs are taxed on listed shares and equity mutual funds, why TDS is deducted on redemption, repatriable vs non-repatriable holdings, and the Form 145/146 steps to move the money abroad.",
         read="7 min", body="""
<p>Many NRIs still hold shares and mutual funds bought while they lived in India. Selling them is simple. Getting the money abroad depends on how the holdings are classified and whether the tax has been settled.</p>
<h2>Repatriable or non-repatriable?</h2>
<ul>
<li><b>Repatriable:</b> investments made from NRE money or foreign remittance, usually through a PIS (portfolio investment scheme) account on the repatriable side. Sale proceeds can go to your NRE account.</li>
<li><b>Non-repatriable:</b> holdings bought while you were resident, or with NRO money. Sale proceeds go to NRO and come out under the <a href="{g:usd-1-million-repatriation-limit}">USD 1 million NRO facility</a>.</li>
</ul>
<p>If you still hold investments in a resident demat or folio after becoming an NRI, update your status with the broker and fund houses. Banks will ask about this.</p>
<h2>How gains are taxed (listed equity and equity funds)</h2>
<div class="table-wrap"><table><thead><tr><th>Holding</th><th>Rate for sales after 23 July 2024</th></tr></thead><tbody>
<tr><td>Up to 12 months (short-term)</td><td>20%, plus surcharge and cess</td></tr>
<tr><td>More than 12 months (long-term)</td><td>12.5% on gains above ₹1.25 lakh a year, plus surcharge and cess</td></tr>
</tbody></table></div>
<p>Debt funds, unlisted shares and other assets follow different rules. The CA works out each line.</p>
<h2>Why TDS is already deducted</h2>
<p>For NRIs, the broker or fund house deducts tax at source when you redeem. It is often higher than the final tax (for example, it may not net off losses or the yearly exemption). Any excess can be claimed back by <a href="{g:nri-tds-refund}">filing an Indian return</a>.</p>
<h2>Moving the money abroad</h2>
<ol>
<li>Download the capital gains statement from your broker or the registrar (CAMS / KFintech for funds).</li>
<li>Check the TDS in Form 26AS / AIS matches.</li>
<li>CA issues Form 146 showing the gains and tax deducted.</li>
<li>File Form 145; submit both to your bank with the request letter.</li>
</ol>
<p>Your country of residence may tax these gains too. A <a href="{g:dtaa-trc-form-10f-nri}">tax treaty</a> decides who taxes what and gives credit for Indian tax.</p>
<p>Capital gains cases are {price_complex} incl. GST for Form 146 with bank paperwork. <a href="{get-started}">Get a free check</a>.</p>
""", faqs=[
        ("Do NRIs get the ₹1.25 lakh exemption on equity gains?", "Yes. The yearly exemption on long-term gains from listed equity shares and equity-oriented funds applies to NRIs as well."),
        ("Why was TDS deducted when I redeemed my mutual fund?", "Fund houses must deduct tax at source on redemptions by NRIs. If more was deducted than your actual tax, you can claim the difference in your Indian income tax return."),
        ("Can mutual fund proceeds go straight to my overseas account?", "Proceeds are paid to your Indian bank account (NRE or NRO depending on how the investment was made). From NRO, they go abroad with Form 145 and Form 146."),
    ]),

    dict(slug="repatriate-pension-pf-nri", cat="tax",
         seo="NRI pension, EPF and PPF: tax and repatriation from India (2026)",
         h1="Pension, EPF and PPF: how NRIs get retirement money out of India",
         desc="How Indian pension, EPF withdrawals and PPF maturity proceeds are taxed for NRIs, which account they land in, and what the bank needs to send them abroad.",
         read="6 min", body="""
<p>Retirement money is one of the most common reasons NRIs and retired parents who have moved abroad need Form 145 and Form 146. Each type has its own rules.</p>
<h2>Pension</h2>
<ul>
<li>Indian pension is credited to your NRO account.</li>
<li><b>Tax:</b> pension for services in India is generally taxable in India. Whether your country of residence also taxes it, and who gets the first right, depends on the treaty. Government pensions are often taxable only in India under treaties; private pensions are often taxable in the country of residence. The CA checks your treaty.</li>
<li>Current income such as pension can be remitted abroad after tax. Banks still ask for Form 145 and, above the threshold, Form 146.</li>
</ul>
<h2>EPF (Employees' Provident Fund)</h2>
<ul>
<li>You can usually withdraw your EPF after leaving employment in India and moving abroad.</li>
<li>The withdrawal is tax-free if you completed five years of continuous service (including service with previous employers if the account was transferred). If not, the employer's contribution and interest become taxable, and TDS applies.</li>
<li>Interest earned after you stop contributing may be taxable. Keep the EPF passbook.</li>
<li>Have the money paid into your NRO account, then repatriate it.</li>
</ul>
<h2>PPF (Public Provident Fund)</h2>
<ul>
<li>NRIs cannot open a new PPF account. An account opened while you were resident can usually be continued until maturity on a non-repatriation basis; check the latest post office / bank rules for your account.</li>
<li>Maturity proceeds and interest are generally tax-free in India.</li>
<li>Proceeds go to your NRO account and can be sent abroad within the <a href="{g:usd-1-million-repatriation-limit}">USD 1 million limit</a>.</li>
</ul>
<h2>What the bank will ask for</h2>
<ul class="ticks"><li>Pension payment order or pension credit statement</li><li>EPF or PPF closure / settlement statement</li><li>Form 26AS / AIS showing any TDS</li><li>Form 146 from a CA (taxable amounts) and Form 145</li></ul>
<p>We prepare Form 146 for pension and provident fund cases at {price_std} incl. GST, with Form 145 free. <a href="{get-started}">Ask us what your bank needs</a>.</p>
""", faqs=[
        ("Is my Indian pension taxable if I live abroad?", "Pension for services rendered in India is generally taxable in India. Whether your country of residence also taxes it depends on the tax treaty; you usually get a credit for tax paid in one country."),
        ("Is EPF withdrawal taxable for NRIs?", "It is tax-free after five years of continuous service. Before that, part of the withdrawal is taxable and TDS applies."),
        ("Can I keep my PPF after becoming an NRI?", "Generally you can continue an existing PPF account until maturity but cannot open a new one or extend it as an NRI. Check the current rules with your bank or post office."),
    ]),

    dict(slug="gift-from-parents-to-nri", cat="property",
         seo="Gift from parents in India to NRI child: tax, LRS and repatriation",
         h1="Gifting money from parents in India to an NRI child: tax, LRS and the forms",
         desc="Two legal routes for resident parents to give money to an NRI son or daughter, how gifts between relatives are taxed (they are not), the LRS limit, and when Form 145/146 is needed.",
         read="6 min", body="""
<p>Parents in India often want to help a child who lives abroad: a home deposit, school fees for grandchildren, or simply their share of family money. There are two clean ways to do it.</p>
<h2>Is the gift taxed?</h2>
<p>Gifts between close relatives (parents, children, siblings, spouses and certain others defined in the law) are <b>not taxable</b> for the person receiving them in India, whatever the amount. Your country of residence may have its own reporting or gift tax rules, so check there.</p>
<h2>Route 1: parent sends money abroad under LRS</h2>
<ul>
<li>The resident parent remits directly to the child's overseas account under the <a href="{g:lrs-vs-nro-usd-1-million-limit}">Liberalised Remittance Scheme</a>, up to USD 2,50,000 per parent per financial year.</li>
<li>The bank collects TCS above the yearly threshold. The parent can adjust it against their own income tax or claim it as a refund.</li>
<li>Gifts under LRS are usually on the list where Form 145/146 is not required, but each bank's checklist differs.</li>
</ul>
<h2>Route 2: parent gifts into the child's NRO account</h2>
<ul>
<li>A resident can gift rupees to an NRI relative by bank transfer into the relative's NRO account. This also falls within the parent's LRS limit.</li>
<li>The child then repatriates it from NRO under the <a href="{g:usd-1-million-repatriation-limit}">USD 1 million facility</a>, with Form 145 and, if the bank asks, Form 146 showing the money is a non-taxable gift.</li>
</ul>
<h2>Paperwork that keeps the bank happy</h2>
<ul class="ticks"><li>A simple gift deed or gift letter signed by the parent</li><li>The parent's bank statement showing the transfer</li><li>Proof of relationship (birth certificate or passport pages)</li><li>Child's NRO statement showing the credit</li></ul>
<h2>Which route is better?</h2>
<p>Route 1 is faster when the parent has the money ready and is comfortable with TCS being collected and adjusted later. Route 2 helps when the money will first be used in India, or when the parent prefers to keep it in rupees until the child decides. If the money is large, splitting between both parents' LRS limits and across financial years is common.</p>
<p>Unsure which applies? <a href="{get-started}">Send us the amount and countries</a> and we will tell you the cleanest route and what your bank will ask for.</p>
""", faqs=[
        ("Is a gift from my parents taxable for me as an NRI?", "No, gifts from relatives as defined in Indian tax law are not taxable for the recipient in India. Check the rules in your country of residence."),
        ("How much can my parents send me abroad in a year?", "Each resident parent can remit up to USD 2,50,000 per financial year under LRS, subject to TCS above the yearly threshold."),
        ("Do I need Form 146 to repatriate a gift from my NRO account?", "Banks often ask for Form 145, and some ask for Form 146, to confirm the money is a non-taxable gift. We check your bank's requirement first."),
    ]),

    dict(slug="oci-foreign-citizen-repatriation", cat="limits",
         seo="Can OCI cardholders repatriate money from India? Rules and limits 2026",
         h1="OCI and foreign citizens of Indian origin: can you repatriate money from India?",
         desc="OCI and PIO cardholders have the same repatriation rights as NRIs: NRO accounts, the USD 1 million limit and Form 145/146. What is different, and what foreign citizens should keep in mind.",
         read="5 min", body="""
<p>If you have taken a foreign passport and hold an OCI card, your Indian money is still yours to bring abroad. For repatriation, Indian exchange control law (FEMA) treats OCI and PIO cardholders much the same as NRIs.</p>
<h2>What is the same as for NRIs</h2>
<ul>
<li>You can hold NRO, NRE and FCNR accounts.</li>
<li>You can repatriate up to <a href="{g:usd-1-million-repatriation-limit}">USD 1 million per financial year</a> from NRO balances, after tax.</li>
<li>You need <a href="{p:form-145}">Form 145</a> and, for taxable amounts, <a href="{p:form-146}">Form 146</a>, in the same way.</li>
<li>You can inherit, buy (except agricultural land, plantation and farmhouse) and sell property in India.</li>
</ul>
<h2>What is different</h2>
<ul>
<li><b>Name and passport changes.</b> Your Indian accounts and PAN may still show your old passport or name. Banks match these closely, so update KYC first.</li>
<li><b>Accounts opened as a resident.</b> If you moved abroad and then changed citizenship, your old resident accounts must be re-designated as NRO. Banks will not process a remittance from a resident savings account.</li>
<li><b>Certain nationalities.</b> Citizens of some neighbouring countries need specific RBI permission for property and certain transactions. Ask before you start.</li>
</ul>
<h2>Tax still follows residence</h2>
<p>Indian tax depends on your residential status under tax law (mainly days in India), not your citizenship. Most OCI cardholders living abroad are non-residents for tax and are taxed in India only on Indian income. A <a href="{g:dtaa-trc-form-10f-nri}">tax treaty</a> with your country helps avoid double tax.</p>
<p>Whether you live in the US, UK, Canada, Australia, Singapore or the Gulf, the Indian side works the same way. <a href="{get-started}">Get a free check</a> of what your bank needs.</p>
""", faqs=[
        ("Can an OCI cardholder repatriate property sale proceeds?", "Yes. OCI and PIO cardholders can repatriate sale proceeds from NRO within USD 1 million per financial year, with Form 145, Form 146 and the sale documents."),
        ("Do OCI holders need Form 145 and Form 146?", "Yes, on the same basis as NRIs: Form 145 for most remittances from NRO, and Form 146 when the money is taxable and above the threshold."),
        ("Can I keep my NRE account after becoming a foreign citizen?", "Yes. OCI and PIO cardholders can hold NRE, NRO and FCNR accounts. Update your passport details with the bank."),
    ]),

    dict(slug="nri-tds-refund", cat="tax",
         seo="NRI TDS refund: how to claim back excess tax deducted in India (2026)",
         h1="NRI TDS refund: how to get back excess tax deducted in India",
         desc="Why NRIs often have more tax deducted than they owe (property sale, NRO interest, mutual funds), how to claim it back by filing an Indian income tax return, and timelines.",
         read="6 min", body="""
<p>For NRIs, Indian tax law asks the payer to deduct tax at source at fairly high rates. On a property sale, an NRO deposit or a mutual fund redemption, the TDS is often more than the actual tax. The only way to get the excess back is to file an Indian income tax return.</p>
<h2>Where excess TDS usually comes from</h2>
<ul>
<li><b>Property sale:</b> the buyer deducts on the full sale price, but tax is due only on the gain. This can be a very large amount. See <a href="{g:tds-on-nri-property-sale}">TDS on NRI property sale</a>.</li>
<li><b>NRO interest:</b> deducted at about 30% plus surcharge and cess, while a <a href="{g:dtaa-trc-form-10f-nri}">treaty rate</a> may be lower.</li>
<li><b>Mutual funds and shares:</b> TDS on redemption may ignore losses, the ₹1.25 lakh exemption on equity, or reinvestment exemptions.</li>
<li><b>Low total income:</b> if your Indian income is small, part of it may not be taxable at all.</li>
</ul>
<h2>How to claim it</h2>
<ol>
<li>Download Form 26AS and AIS from the e-filing portal; check every TDS entry is there.</li>
<li>Collect the documents behind each income: sale deed and cost, capital gains statements, interest certificates.</li>
<li>File your Indian income tax return for the year, showing the actual income and tax, and claiming the TDS credit.</li>
<li>Pre-validate an Indian bank account (NRO is fine) on the portal; refunds are paid only into a pre-validated Indian account.</li>
<li>E-verify the return. The refund, with interest where due, follows after processing.</li>
</ol>
<h2>Deadlines</h2>
<p>For most NRIs, the return is due by <b>31 July</b> after the end of the financial year (March). A belated return can usually be filed until 31 December, with a late fee. Miss both and getting the refund becomes much harder.</p>
<h2>Better: avoid the excess in the first place</h2>
<p>For property sales, a <a href="{g:lower-tds-certificate-nri}">lower TDS certificate</a> before registration means the buyer deducts only on the real gain, so you are not waiting a year for your own money.</p>
<p>Once the tax is settled, the money in NRO can be repatriated with Form 145 and Form 146. <a href="{get-started}">Talk to us</a> about both.</p>
""", faqs=[
        ("How long does an NRI income tax refund take?", "After you file and e-verify the return, refunds are usually processed within a few weeks to a few months. Interest is added where the law allows."),
        ("Can the refund be paid into my foreign bank account?", "Refunds are paid into a pre-validated Indian bank account. NRIs normally use their NRO account, and can then repatriate it."),
        ("What if I missed the 31 July deadline?", "You can usually still file a belated return until 31 December of that year, with a late fee."),
    ]),

    dict(slug="form-145-146-foreign-vendor-payments", cat="basics",
         seo="Form 145/146 for foreign vendor payments: software, services, royalty (2026)",
         h1="Form 145 and Form 146 for businesses paying foreign vendors",
         desc="When an Indian company or freelancer paying for foreign software, services, royalties or consulting needs Form 145 and Form 146, how tax and DTAA apply, and the documents to collect from the vendor.",
         read="7 min", body="""
<p>Form 145 and Form 146 are not just for NRIs. Any Indian business paying a foreign party for something that may be taxable in India needs them before the bank will release the payment.</p>
<h2>Payments that usually need the forms</h2>
<ul>
<li>Software licences and SaaS subscriptions</li>
<li>Consulting, design, marketing and other professional services</li>
<li>Royalties, licence fees, franchise fees</li>
<li>Interest on foreign loans</li>
<li>Commission to overseas agents</li>
</ul>
<p>Payments for imports of goods, and many items on the exempt list, normally do not need them. Your bank's checklist decides in practice.</p>
<h2>What the CA decides in Form 146</h2>
<ol>
<li><b>Is the payment taxable in India at all?</b> Many service and software payments are not taxable in India once the treaty is applied, but some are (for example, fees for technical services in some treaties, or royalties).</li>
<li><b>At what rate?</b> The lower of the Indian law rate and the treaty rate, if the vendor gives a TRC and Form 10F.</li>
<li><b>Who bears the tax?</b> If your contract says the vendor gets the full amount, the tax is grossed up and is a cost to you.</li>
</ol>
<h2>Documents to collect from the vendor</h2>
<ul class="ticks"><li>Invoice and contract or order</li><li>Tax Residency Certificate for the year</li><li>Form 10F details</li><li>No-permanent-establishment declaration</li><li>Beneficiary bank details matching the invoice</li></ul>
<p>Collect these once a year from regular vendors; then each payment is quick.</p>
<h2>Thresholds</h2>
<p>Form 146 is generally needed when the payment is taxable and the amount paid to that party in the financial year crosses ₹5 lakh. Below that, Form 145 alone may do. More in <a href="{g:do-i-need-form-146}">Do I need Form 146?</a></p>
<h2>Getting it wrong</h2>
<p>If tax is short-deducted, the Indian payer can be treated as in default, face interest and penalties, and lose the expense deduction. That risk sits with you, not the vendor.</p>
<p>We handle per-invoice and monthly plans for businesses. <a href="{get-started}">Tell us your vendors and volumes</a> and we will quote.</p>
""", faqs=[
        ("Do I need Form 146 for a SaaS subscription paid abroad?", "Often yes, if the bank treats it as a potentially taxable payment and the yearly amount crosses ₹5 lakh. The CA certifies whether tax applies under the treaty, which in many software cases it does not."),
        ("What documents should a foreign vendor give me?", "An invoice, contract, Tax Residency Certificate, Form 10F details and a no-permanent-establishment declaration, plus bank details matching the invoice."),
        ("Who is liable if tax is not deducted on a foreign payment?", "The Indian payer. Short deduction can lead to interest, penalties and disallowance of the expense."),
    ]),
]

CATEGORIES = [
    ("basics", "Form 145 and Form 146 basics", "What the forms are, when you need them, what they cost and what goes wrong."),
    ("limits", "Repatriation, accounts and limits", "NRO vs NRE, the USD 1 million limit, LRS and moving money abroad."),
    ("property", "Property, inheritance and gifts", "Selling property, TDS, inheritance and money from family."),
    ("tax", "Tax, DTAA and other income", "Treaty rates, shares and funds, pension and provident fund, TDS refunds."),
]

# Categories for the guides that were already live before 30 Nov 2026
EXISTING_CATS = {
    "15ca-15cb-replaced-by-form-145-146": "basics", "do-i-need-form-146": "basics", "how-to-file-form-145-online": "basics",
    "15ca-15cb-charges": "basics", "why-banks-reject-remittances": "basics", "purpose-codes-for-remittance": "basics",
    "how-nris-repatriate-money-from-india": "limits", "nro-vs-nre-repatriation": "limits", "usd-1-million-repatriation-limit": "limits",
    "nro-to-nre-transfer": "limits",
    "nri-property-sale-repatriation": "property", "tds-on-nri-property-sale": "property", "lower-tds-certificate-nri": "property",
    "repatriate-inheritance-nri": "property",
}

# Guides whose Form 146 fee is the property / inheritance / capital gains price
COMPLEX_SLUGS = {"nri-property-sale-repatriation", "tds-on-nri-property-sale", "lower-tds-certificate-nri", "repatriate-inheritance-nri",
                 "sell-inherited-property-nri", "nri-shares-mutual-funds-repatriation"}
