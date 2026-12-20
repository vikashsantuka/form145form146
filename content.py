"""Page content for Form145Form146.com. Edit copy here, then run build.py."""
import html as _h

PURPOSES = ["Property sale proceeds", "Rental income", "Inheritance", "NRO balance / FD interest", "Shares, mutual funds, dividends",
            "Gift or family maintenance", "Business payment to overseas vendor", "Talk to a CA / callback", "Question",
            "Open NRE / NRO account", "Preferential rate at my bank", "Bank forms download", "Other"]
AMOUNTS = ["Under ₹5 lakh", "₹5 – 25 lakh", "₹25 lakh – 1 crore", "₹1 – 5 crore", "Above ₹5 crore", "Not sure yet"]
RES_COUNTRIES = ["United States", "United Kingdom", "Canada", "Australia", "United Arab Emirates", "Singapore", "Germany", "New Zealand",
                 "Saudi Arabia", "Qatar", "Netherlands", "France", "Ireland", "Hong Kong", "India (resident)", "Other"]

COUNTRIES = [
    dict(slug="usa", name="the USA", short="USA", cur="USD", tax="US", note="US citizens and green-card holders report foreign accounts (FBAR/FATCA) in the US, so keep the Form 146 certificate and bank advice for your US tax file."),
    dict(slug="uk", name="the UK", short="UK", cur="GBP", tax="UK", note="UK residents should keep the CA certificate and TDS proof; it supports a foreign tax credit claim on your Self Assessment where India has already taxed the income."),
    dict(slug="canada", name="Canada", short="Canada", cur="CAD", tax="Canadian", note="Canadian residents report worldwide income, so the Indian TDS shown on your Form 146 helps you claim a foreign tax credit with the CRA."),
    dict(slug="australia", name="Australia", short="Australia", cur="AUD", tax="Australian", note="Australian tax residents can usually offset Indian tax paid; the Form 146 and TDS certificate are the evidence your accountant will ask for."),
    dict(slug="uae", name="the UAE", short="UAE", cur="AED", tax="UAE", note="The UAE has no personal income tax, so getting the Indian TDS right first time matters: a Tax Residency Certificate from the UAE can lower Indian TDS under the India–UAE DTAA on some income."),
    dict(slug="singapore", name="Singapore", short="Singapore", cur="SGD", tax="Singapore", note="Singapore does not tax most foreign-sourced personal income, so DTAA relief in India is often the only way to reduce tax on interest or dividends."),
    dict(slug="germany", name="Germany", short="Germany", cur="EUR", tax="German", note="German residents can generally credit Indian tax against German tax on the same income; keep Form 146 and Form 16A/TDS proof."),
    dict(slug="new-zealand", name="New Zealand", short="New Zealand", cur="NZD", tax="New Zealand", note="New Zealand residents are taxed on worldwide income and can usually claim credit for Indian tax paid; your Form 146 records what was deducted."),
]

BANKS = [
    ("axis-bank", "Axis Bank"), ("hdfc-bank", "HDFC Bank"), ("icici-bank", "ICICI Bank"), ("idfc-first-bank", "IDFC FIRST Bank"),
    ("sbi", "State Bank of India (SBI)"), ("bank-of-baroda", "Bank of Baroda"), ("bank-of-india", "Bank of India"), ("yes-bank", "Yes Bank"),
    ("dbs-bank", "DBS Bank India"), ("kotak-mahindra-bank", "Kotak Mahindra Bank"), ("hsbc", "HSBC India"), ("standard-chartered", "Standard Chartered India"),
]

USE_CASES = [
    dict(slug="property-sale-proceeds", short="Property sale proceeds", title="Repatriate property sale proceeds from India",
         intro="Sold a flat, plot or house in India? The buyer has deducted TDS, the money is sitting in your NRO account, and your bank wants Form 145 and Form 146 before it will send it abroad.",
         points=["Sale deed, buyer's TDS certificate and Form 26AS/AIS entry", "Purchase deed (or inheritance papers) to show cost of acquisition", "Capital gains computation: long-term gains on property held over 24 months are taxed at 12.5% plus surcharge and cess for NRIs",
                 "If too much TDS was deducted, we tell you how much you can claim back through your Indian return", "Up to USD 1 million per financial year can go out from NRO balances; larger amounts are planned across years"],
         faq=[("Do I need Form 146 to repatriate property sale proceeds?", "Almost always. Sale proceeds are usually above ₹5 lakh and the gain is taxable, so banks ask for the CA certificate (Form 146) along with Form 145."),
              ("Can I send the full sale amount abroad in one go?", "From an NRO account you can send up to USD 1 million per financial year, including sale proceeds. If the amount is larger we plan the transfer across financial years.")]),
    dict(slug="rental-income", short="Rental income", title="Repatriate rental income from India",
         intro="Rent from your Indian property lands in your NRO account after the tenant deducts TDS. Sending it abroad needs a Form 145 declaration and, above the threshold, a Form 146 CA certificate.",
         points=["Rent agreement and tenant TDS certificates", "NRO statement showing rent credits", "Municipal tax and standard deduction worked into the tax computation",
                 "One certificate can cover a year's accumulated rent", "We remind you before your next annual transfer"],
         faq=[("Can I repatriate rent every month?", "Yes, but most NRIs batch it quarterly or yearly to save on certificate and bank charges. We can set up a yearly reminder."),
              ("My tenant did not deduct TDS. What now?", "The tax still has to be paid. Our CA computes it, you pay it as self-assessment tax, and the certificate then reflects that the tax is settled.")]),
    dict(slug="inheritance", short="Inheritance", title="Repatriate inherited money from India",
         intro="India has no inheritance tax, but banks still need proof that the money you inherited is clean and tax-settled before it can leave the country.",
         points=["Will, probate or succession certificate, or legal heir certificate", "Death certificate and proof of relationship", "Bank or demat statements of the deceased",
                 "Income earned after the death (interest, rent) is taxable in your hands and is computed separately", "Up to USD 1 million per financial year from your NRO account"],
         faq=[("Is inherited money taxable in India?", "The inheritance itself is not taxed. Income that the inherited assets earn after you receive them, and gains when you sell them, are taxable."),
              ("I inherited a property and sold it. Which page applies?", "Both. The sale is a capital gains case, and the original cost is the cost to the previous owner. Start with the property sale page or simply ask us.")]),
    dict(slug="nro-account-balance", short="NRO balance and FD interest", title="Transfer your NRO account balance abroad",
         intro="Your NRO account collects pension, interest, dividends and old savings. Moving that balance to your overseas account is legal up to USD 1 million a year with Form 145 and Form 146.",
         points=["NRO statement and FD interest certificates", "TDS certificates (usually 30% plus cess on NRO interest unless a DTAA rate applies)", "Tax Residency Certificate and Form 10F to claim the lower DTAA rate",
                 "Source of the original deposit if the bank asks", "Option to move money NRO to NRE within the same USD 1 million limit"],
         faq=[("Can I move NRO money to my NRE account instead?", "Yes. An NRO to NRE transfer counts towards the same USD 1 million yearly limit and needs the same Form 145 and Form 146 paperwork."),
              ("Why was 30% deducted from my NRO interest?", "That is the default TDS rate for non-residents. With a Tax Residency Certificate and Form 10F, many DTAAs cap tax on interest at 10% to 15%.")]),
    dict(slug="shares-mutual-funds", short="Shares and mutual funds", title="Repatriate money from shares and mutual funds",
         intro="Redeemed mutual funds or sold shares held through your NRO demat? The gains have been taxed at source, and Form 145/146 lets you move the proceeds out.",
         points=["Capital gains statement from the fund house or broker", "Contract notes and demat holding statement", "Dividend TDS certificates",
                 "Short-term and long-term gains computed with current rates", "Portfolio investment (PIS/NRO) routing checked"],
         faq=[("Are mutual fund redemptions for NRIs taxed at source?", "Yes, fund houses deduct TDS on capital gains for NRIs. The certificate confirms the tax and the amount you can send out.")]),
    dict(slug="gift-family-maintenance", short="Gifts and family support", title="Send money abroad as a gift or for family",
         intro="Parents in India gifting money to children abroad, or supporting a family member overseas, use the Liberalised Remittance Scheme. Some of these need Form 145, and the right paperwork avoids TCS surprises.",
         points=["Resident individuals can send up to USD 250,000 per financial year under LRS", "TCS may be collected above ₹10 lakh a year on some LRS purposes and adjusts against the sender's tax",
                 "Gift deed and relationship proof", "Form A2 and the bank's LRS declaration", "We check whether Form 145 is needed at all for your purpose"],
         faq=[("Do gifts to children abroad need Form 146?", "Usually not, because a gift from your own taxed savings is not income of the recipient in India. The bank may still ask for Form 145 or a declaration, and we prepare it.")]),
    dict(slug="business-payments", short="Business payments abroad", title="Form 145/146 for payments to overseas vendors",
         intro="Indian companies, startups and freelancers paying foreign vendors for software, consulting, royalties or services must deduct the right tax and file Form 145 and Form 146 before the bank releases the payment.",
         points=["Invoice and agreement with the overseas party", "Vendor's Tax Residency Certificate, Form 10F and no-PE declaration for DTAA rates", "Equalisation levy and TDS position checked",
                 "Gross-up computation when you bear the tax", "Monthly or per-invoice certificates with quick turnaround"],
         faq=[("Does every payment to a foreign vendor need Form 146?", "No. Some payments are on the exempt list and need no form, and small taxable payments may need only Form 145. We check each payment type."),
              ("Can you handle a monthly volume of invoices?", "Yes. Businesses get a fixed monthly rate and a single point of contact. Ask for a quote.")]),
]

FAQS = [
    ("What are Form 145 and Form 146?", "They are the new names for Form 15CA and Form 15CB. Form 145 is the online declaration you file on the income tax portal before money is sent abroad. Form 146 is the certificate from a practising Chartered Accountant that confirms the nature of the payment, the tax due and the TDS rate. They replaced 15CA and 15CB from 1 April 2026 under the Income-tax Act, 2025 and the Income-tax Rules, 2026."),
    ("Is Form 145 the same as Form 15CA?", "Yes, in purpose. Form 145 does the job Form 15CA used to do, and Form 146 does the job of Form 15CB. Banks now ask for the new forms, but many people and even some bank staff still say 15CA/15CB."),
    ("When do I need Form 146 (the CA certificate)?", "When the money you are sending is taxable in India and the amount is above the threshold (₹5 lakh in a financial year under the old rules, which the new rules broadly carried forward), the bank will ask for Form 146 alongside Form 145. Property sale proceeds, rent, NRO interest and business payments abroad commonly need it. We confirm this free for your case."),
    ("How much does it cost?", "Form 145 filing is free. A Form 146 CA certificate with complete bank paperwork costs ₹999 for standard cases (rent, NRO interest, savings, dividends, gifts) and ₹1,499 for property sale, inheritance and business payments, which include a capital gains or tax computation. Customers referred by a partner bank pay ₹499. All prices include GST. Courier, notarisation and apostille are charged at actual cost and agreed upfront."),
    ("How fast will I get my certificate?", "Usually within 24 to 48 working hours after we have your complete documents. Simple NRO interest or rent cases are often done the same day."),
    ("Do I need to visit India or my bank branch?", "No. The work is done online and over WhatsApp. Most banks accept the remittance request through internet banking, email from your registered address or your relationship manager. Where a bank insists on originals, we arrange pick-up or courier."),
    ("Which banks do you work with?", "All of them. The forms are the same for every bank. We regularly prepare paperwork for Axis, HDFC, ICICI, SBI, Kotak, IDFC FIRST, Bank of Baroda, Bank of India, Yes Bank, DBS, HSBC and Standard Chartered, and we keep their current remittance forms ready."),
    ("How much money can an NRI send out of India each year?", "From NRO balances, including sale proceeds of assets, up to USD 1 million per financial year, after taxes are paid. NRE and FCNR balances are freely repatriable. Residents can send up to USD 250,000 a year under the Liberalised Remittance Scheme."),
    ("Do I need Form 145/146 to send money from my NRE account?", "Usually not, because NRE balances are already tax-paid or exempt and freely repatriable. Some banks still ask for a declaration. Tell us your bank and we will tell you exactly what it wants."),
    ("Can you reduce the tax I pay?", "We apply the lowest legal rate. That includes DTAA rates with your country of residence when you have a Tax Residency Certificate and Form 10F, correct capital gains computation, and claiming back excess TDS through your Indian return."),
    ("What if my bank rejects the remittance?", "We fix it. Common reasons are a mismatch between Form 145 and Form 146, the wrong purpose code on Form A2, or missing source-of-funds documents. Corrections for our own certificates are free."),
    ("Is my data safe?", "Documents are shared over encrypted channels and only with the CA working on your case. We never ask for your internet banking password or OTP, and we never receive or move your money: your bank sends it directly to your overseas account."),
    ("Who signs Form 146?", "An independent practising Chartered Accountant with a valid UDIN for each certificate. You can verify the UDIN on the ICAI website."),
    ("Do you help businesses paying overseas vendors?", "Yes. Indian companies paying for foreign software, services, royalties or consulting need the same forms. We offer per-invoice and monthly plans."),
    ("What happens if Form 145/146 is wrong or not filed?", "The payer can face penalties and interest for short deduction of tax, and banks can hold the transfer. Getting the nature of payment, the DTAA position and the tax right the first time avoids both."),
]

GUIDES = [
    dict(slug="15ca-15cb-replaced-by-form-145-146", h1="15CA and 15CB are now Form 145 and Form 146: what changed in 2026",
         desc="From 1 April 2026 Form 15CA became Form 145 and Form 15CB became Form 146. What changed, what stayed the same, and what NRIs should do now.",
         read="5 min", body="""
<p>If your bank asked you for "Form 145 and Form 146" and you have only ever heard of 15CA and 15CB, you are not alone. The new Income-tax Act, 2025 and the Income-tax Rules, 2026 came into force on 1 April 2026 and renumbered almost every form. The remittance forms were renamed along with them.</p>
<h2>The short version</h2>
<div class="table-wrap"><table><thead><tr><th>Old name (till 31 March 2026)</th><th>New name (from 1 April 2026)</th><th>What it is</th></tr></thead><tbody>
<tr><td>Form 15CA</td><td><b>Form 145</b></td><td>Online declaration by the person sending money abroad, filed on the income tax e-filing portal</td></tr>
<tr><td>Form 15CB</td><td><b>Form 146</b></td><td>Certificate from a practising Chartered Accountant on the nature of the payment, tax due and TDS rate</td></tr>
<tr><td>Rule 37BB</td><td>Rule 220</td><td>The rule that sets out when the forms are needed</td></tr>
</tbody></table></div>
<h2>What stayed the same</h2>
<ul>
<li>The purpose: India wants tax settled before taxable money leaves the country.</li>
<li>The order: the CA certificate (Form 146) is prepared first, then the declaration (Form 145) is filed referencing it, then both go to the bank with Form A2.</li>
<li>Who signs: Form 146 still has to be issued by a practising CA with a UDIN.</li>
<li>The limits: NRIs can still repatriate up to USD 1 million a financial year from NRO balances.</li>
</ul>
<h2>What changed</h2>
<ul>
<li>Form names and section references. Certificates and declarations now refer to the 2025 Act, so a template from last year is out of date.</li>
<li>Portal workflows were updated for the new forms. Drafts saved under the old forms cannot be reused.</li>
<li>Banks updated their checklists at different speeds. Some branches still print "15CA/15CB" on their forms; the content they need is the new form.</li>
</ul>
<h2>What you should do</h2>
<p>If you are sending money abroad in the 2026-27 financial year, make sure the certificate you hand your bank is a Form 146 under the new Act. A 15CB issued before 1 April 2026 will not be accepted for a new remittance. If you have a transfer in progress, <a href="{get-started}">send us your details</a> and we will check what your bank needs, free.</p>
"""),
    dict(slug="how-nris-repatriate-money-from-india", h1="How NRIs repatriate money from India in 2026: step by step",
         desc="A practical 2026 guide for NRIs moving money from India to their overseas account: NRO vs NRE, Form 145 and 146, Form A2, limits and timelines.",
         read="7 min", body="""
<p>Moving your own money out of India is legal and routine, but the paperwork trips people up. Here is the process we follow for thousands of NRIs, in the order it actually happens.</p>
<h2>1. Work out which account the money is in</h2>
<p><b>NRE and FCNR</b> balances are freely repatriable. You can usually transfer them online with no Form 145/146. <b>NRO</b> balances (rent, pension, interest, sale proceeds, inheritance, old savings) can go out up to <b>USD 1 million per financial year</b>, after tax is settled. That is where Form 145 and Form 146 come in.</p>
<h2>2. Collect the source documents</h2>
<ul><li>PAN card and passport/visa or OCI card</li><li>NRO bank statement for the period</li><li>Proof of where the money came from: sale deed, rent agreement, will, FD certificates, capital gains statement</li><li>TDS certificates and your Form 26AS / AIS</li><li>Tax Residency Certificate and Form 10F if you want a lower DTAA rate</li></ul>
<h2>3. Get Form 146 from a Chartered Accountant</h2>
<p>The CA checks the nature of the money, computes the tax, applies any DTAA benefit and certifies it in Form 146 with a UDIN.</p>
<h2>4. File Form 145 on the income tax portal</h2>
<p>Form 145 is filed from your PAN login, referencing the Form 146 details. We prepare it with you so the two forms match exactly, which is the number one reason banks bounce requests.</p>
<h2>5. Submit to your bank with Form A2</h2>
<p>Your bank needs Form 145 acknowledgement, Form 146, Form A2 (the FEMA remittance application with the right purpose code) and its own request letter. Many banks accept these online or by email from your registered address.</p>
<h2>6. The bank sends the money</h2>
<p>Once the bank's treasury clears it, the money typically reaches your overseas account in one to three working days. Ask your bank for its card rate and whether a better rate is available for larger amounts.</p>
<h2>How long does it take end to end?</h2>
<p>With complete documents: certificate in 24 to 48 hours, bank processing two to five working days. Delays almost always come from missing source documents, so start with step 2.</p>
"""),
    dict(slug="do-i-need-form-146", h1="Do I need Form 146? When the CA certificate is required",
         desc="Not every remittance needs a CA certificate. When you need Form 146, when Form 145 alone is enough, and when you need neither.",
         read="5 min", body="""
<p>Banks often ask for "both forms" by default. Sometimes that is right, sometimes it costs you time for nothing. Here is how the decision works.</p>
<h2>You usually need Form 145 and Form 146 when</h2>
<ul><li>The money is taxable in India (rent, interest, capital gains, business income, fees, royalties), and</li><li>The amount sent in the financial year is above ₹5 lakh, and</li><li>You do not have a specific order from the tax department for a lower or nil deduction.</li></ul>
<h2>Form 145 alone may be enough when</h2>
<ul><li>The taxable amount is small (within the threshold), or</li><li>You hold a tax officer's certificate or order for lower or nil deduction, in which case that order replaces the CA's work for the rate.</li></ul>
<h2>Neither form may be needed when</h2>
<ul><li>The payment is on the specified exempt list (for example many LRS remittances by residents, such as education fees or travel), or</li><li>You are sending money from an NRE or FCNR account that is already freely repatriable.</li></ul>
<div class="note">These are the rules as broadly carried forward into the 2026 Rules. Your bank's own checklist can be stricter. We check your case and your bank's requirement free before you pay anything.</div>
<h2>Why getting this right matters</h2>
<p>A wrong "not needed" can mean a held remittance or a penalty notice later. A wrong "needed" just costs you money. We tell you which one it is.</p>
"""),
    dict(slug="nri-property-sale-repatriation", h1="Selling property in India as an NRI: getting the sale proceeds abroad",
         desc="TDS, capital gains at 12.5%, lower TDS certificates, the USD 1 million limit and the Form 145/146 paperwork to repatriate property sale proceeds.",
         read="8 min", body="""
<p>Property sales are the biggest single reason NRIs come to us. The amounts are large, the buyer deducts a lot of tax, and banks scrutinise every document.</p>
<h2>Before the sale: TDS by the buyer</h2>
<p>When an NRI sells property, the buyer must deduct tax at source on the capital gain, and in practice often on the whole sale price. If your actual gain is small, apply for a <b>lower deduction certificate</b> before registration so the buyer deducts less. This alone can save lakhs that would otherwise wait for a refund.</p>
<h2>Capital gains in 2026</h2>
<ul><li>Property held for more than 24 months: long-term capital gain taxed at 12.5% plus surcharge and cess for NRIs, without indexation.</li><li>Held for 24 months or less: short-term gain taxed at slab rates.</li><li>Reinvestment in a residential house or specified bonds can reduce or remove the tax, within limits.</li></ul>
<h2>After the sale: moving the money</h2>
<ol><li>Sale proceeds go to your NRO account.</li><li>A CA computes the actual gain and tax and issues Form 146.</li><li>You file Form 145 and submit both to the bank with Form A2.</li><li>Up to USD 1 million per financial year can be sent out from NRO; larger amounts are spread across financial years.</li></ol>
<h2>Documents checklist</h2>
<ul><li>Sale deed and purchase deed (or inheritance documents)</li><li>Buyer's TDS certificate and AIS/26AS</li><li>Bank statement showing the sale credit</li><li>Cost of improvement bills, if any</li><li>PAN, passport, and TRC/Form 10F if relevant</li></ul>
<p>Excess TDS is not lost. You claim it back when you file your Indian return, and we can handle that too.</p>
"""),
    dict(slug="nro-vs-nre-repatriation", h1="NRO vs NRE: which account to use for repatriation",
         desc="NRE is freely repatriable, NRO is capped at USD 1 million a year. How the two accounts differ for tax and for sending money abroad.",
         read="4 min", body="""
<div class="table-wrap"><table><thead><tr><th></th><th>NRE account</th><th>NRO account</th></tr></thead><tbody>
<tr><td>Money that goes in</td><td>Foreign earnings sent to India</td><td>Income earned in India: rent, pension, dividends, sale proceeds</td></tr>
<tr><td>Interest tax in India</td><td>Exempt</td><td>Taxable, TDS usually 30% plus cess (lower under DTAA)</td></tr>
<tr><td>Repatriation</td><td>Fully and freely repatriable</td><td>Up to USD 1 million per financial year</td></tr>
<tr><td>Form 145 / 146</td><td>Usually not needed</td><td>Usually needed for taxable amounts</td></tr>
</tbody></table></div>
<h2>Which should you use?</h2>
<p>Keep foreign earnings in NRE: they stay tax-free and you can take them back anytime. Indian income must go to NRO by law. To move NRO money abroad, or into your NRE account, you need the Form 145/146 paperwork and it counts towards the USD 1 million limit.</p>
<h2>Common mistake</h2>
<p>Depositing Indian rent or sale proceeds into an NRE account. Banks will flag it, and fixing it later is harder than doing it right now. If this has already happened, talk to us before your next transfer.</p>
"""),
    dict(slug="why-banks-reject-remittances", h1="Why banks reject NRI remittances: 7 common Form 145/146 mistakes",
         desc="The seven paperwork errors that make banks hold or return outward remittances, and how to avoid each one.",
         read="5 min", body="""
<ol>
<li><b>Old forms.</b> A Form 15CB issued under the old Act for a remittance made after 1 April 2026. Banks now need Form 146.</li>
<li><b>Mismatched amounts.</b> The amount, currency or beneficiary on Form 145 does not match Form 146 or Form A2.</li>
<li><b>Wrong purpose code.</b> Form A2 needs the RBI purpose code that matches the nature of the money, for example repatriation of sale proceeds versus family maintenance.</li>
<li><b>No source of funds.</b> A large NRO balance with no sale deed, will, or statement to show where it came from.</li>
<li><b>DTAA claimed without documents.</b> A lower treaty rate on Form 146 without a valid Tax Residency Certificate and Form 10F.</li>
<li><b>Limit crossed.</b> NRO transfers that together exceed USD 1 million in the financial year.</li>
<li><b>Wrong account.</b> Indian income parked in an NRE account, or a beneficiary account not in the NRI's name.</li>
</ol>
<p>Each of these is avoidable with a five-minute check before submission. We do that check on every case, and fix our own certificates free if a bank raises a query.</p>
"""),
    dict(slug="repatriate-inheritance-nri", h1="Is inherited money taxable for NRIs? How to repatriate an inheritance",
         desc="No inheritance tax in India, but documents and income after inheritance matter. How NRIs move inherited money abroad with Form 145 and 146.",
         read="5 min", body="""
<p>India does not tax inheritance. What it does tax is the income your inherited assets earn after they become yours, and gains when you sell them. Banks therefore want to see both the inheritance trail and a tax position before money leaves.</p>
<h2>Documents banks look for</h2>
<ul><li>Will and probate, or a succession certificate, or a legal heir certificate</li><li>Death certificate</li><li>Statements showing the transfer of assets to you</li><li>Your PAN and NRO account details</li></ul>
<h2>Tax steps</h2>
<ul><li>Interest or rent earned after the date of inheritance is your income and is taxed.</li><li>If you sell inherited property or shares, the cost and holding period of the previous owner carry over to you.</li><li>Form 146 records the inherited amount as non-taxable and any income or gains as taxable.</li></ul>
<h2>How much can go out?</h2>
<p>Up to USD 1 million per financial year from NRO balances, including inherited money. For larger estates we plan the transfers over successive years.</p>
"""),
    dict(slug="usd-1-million-repatriation-limit", h1="The USD 1 million NRO repatriation limit explained",
         desc="What counts towards the USD 1 million a year NRO limit, what does not, and how to plan larger transfers across financial years.",
         read="4 min", body="""
<p>NRIs and OCI holders can remit up to <b>USD 1 million per financial year</b> (April to March) from their NRO account balances. This covers sale proceeds of assets, inheritance, rent, pension and other balances, after tax is settled.</p>
<h2>What counts</h2>
<ul><li>All transfers from NRO accounts to overseas accounts</li><li>Transfers from NRO to NRE accounts</li><li>Transfers across all your banks combined</li></ul>
<h2>What does not count</h2>
<ul><li>Transfers from NRE or FCNR accounts, which are freely repatriable</li><li>Current income such as rent or dividends that is repatriated as current income (banks treat this separately, so ask which category your bank uses)</li></ul>
<h2>Planning a larger amount</h2>
<p>If you have, say, ₹15 crore of sale proceeds, plan to send part of it in March and the next part in April: two financial years, a few weeks apart. Each tranche needs its own Form 145 and Form 146. We schedule this for you.</p>
"""),
]


NEW_GUIDES = [
    dict(slug="nro-to-nre-transfer", h1="NRO to NRE transfer: rules, limits, documents and Form 145/146",
         desc="How to move money from your NRO account to your NRE account in 2026: the USD 1 million limit, tax, Form 145/146, bank-by-bank process and common mistakes.",
         read="8 min", body="""
<p>An NRO to NRE transfer is the most common way NRIs make Indian money freely usable abroad. Once money is in your NRE account it can be sent overseas at any time without further paperwork, and the interest it earns is tax-free in India. Getting it there takes one round of tax paperwork.</p>
<h2>The rules in one table</h2>
<div class="table-wrap"><table><thead><tr><th>Question</th><th>Answer</th></tr></thead><tbody>
<tr><td>Is NRO to NRE transfer allowed?</td><td>Yes, for NRIs and OCI holders, under the RBI's NRO repatriation facility.</td></tr>
<tr><td>How much per year?</td><td>Up to <b>USD 1 million per financial year</b> (April to March), counting all NRO-to-NRE and NRO-to-abroad transfers across all your banks together.</td></tr>
<tr><td>Is tax payable?</td><td>Not on the transfer itself. The money in NRO must already have suffered tax: TDS on interest and rent, capital gains tax on sale proceeds.</td></tr>
<tr><td>Which forms?</td><td>Form 145 (formerly 15CA) and, for taxable amounts above the threshold, Form 146 (formerly 15CB) from a CA, plus your bank's request letter and Form A2 if it asks for one.</td></tr>
<tr><td>Can I move NRE money back to NRO?</td><td>Yes, freely, but it then becomes NRO money and the limit applies when you move it out again.</td></tr>
</tbody></table></div>
<h2>Step by step</h2>
<ol>
<li><b>Check what the NRO balance is made of.</b> Interest, rent, pension, sale proceeds, inheritance. Each has a different tax position and different proof.</li>
<li><b>Make sure the tax is settled.</b> Compare the TDS shown in your Form 26AS / AIS with the tax actually due. If TDS was short, pay the balance. If it was too high, you can claim it back in your Indian return.</li>
<li><b>Get Form 146 from a Chartered Accountant.</b> The CA certifies the nature of the money and that tax has been paid or deducted, with a UDIN.</li>
<li><b>File Form 145</b> on the income tax portal from your PAN login, quoting the Form 146 acknowledgement.</li>
<li><b>Submit to the bank.</b> Most banks accept an NRO to NRE request through internet banking, secure mail or your relationship manager, with the two forms attached.</li>
<li><b>Bank moves the money</b>, usually within one to three working days.</li>
</ol>
<h2>Documents checklist</h2>
<ul><li>PAN, passport or OCI card</li><li>NRO account statement for the period</li><li>Interest certificates and TDS certificates (Form 16A or the new equivalent)</li><li>Source documents for large credits: sale deed, will or succession certificate, rent agreement</li><li>Tax Residency Certificate and Form 10F if a lower DTAA rate was applied</li></ul>
<h2>Bank notes</h2>
<p>Several banks, including HDFC, ICICI and IDFC FIRST, offer an online NRO to NRE request for current income such as interest, with a self-declaration. For larger or capital amounts, every bank asks for Form 145 and Form 146. Your bank's checklist is on its <a href="{banks}">bank page</a>.</p>
<h2>Mistakes that hold up a transfer</h2>
<ul><li>Crossing USD 1 million across two banks in the same financial year.</li><li>No source document for a large credit in the NRO account.</li><li>A DTAA rate on Form 146 without a valid Tax Residency Certificate.</li><li>Depositing Indian income directly into NRE instead of NRO in the first place.</li></ul>
<p>We prepare the whole NRO to NRE pack: Form 146 from ₹999 incl. GST, Form 145 free. <a href="{get-started}">Start with a free check</a>.</p>
"""),
    dict(slug="how-to-file-form-145-online", h1="How to file Form 145 (formerly 15CA) online: step by step",
         desc="A step-by-step guide to filing Form 145 on the income tax e-filing portal in 2026: which part to choose, linking the CA's Form 146, and fixing common errors.",
         read="9 min", body="""
<p>Form 145 is filed by the person sending the money, from their own PAN login on the income tax e-filing portal. It takes about 15 minutes once you have the details. The hard part is choosing the right part and making the numbers match Form 146 and your bank form exactly.</p>
<div class="note">Menu names on the e-filing portal change from time to time. The steps below describe the 2026 flow; if a label looks different, the order of steps is still the same. Prefer not to do it yourself? <a href="{get-started}">We file it with you free.</a></div>
<h2>Before you start</h2>
<ul><li>Your PAN and e-filing password (NRIs without a portal account can register with PAN and an overseas mobile number)</li><li>Recipient's name, address and country; their bank name and country</li><li>Amount in foreign currency and in rupees, proposed date of remittance</li><li>Nature and purpose of the payment, and the RBI purpose code</li><li>If a CA certificate is needed: the Form 146 acknowledgement number</li></ul>
<h2>Step 1: decide which part applies</h2>
<div class="table-wrap"><table><thead><tr><th>Your case</th><th>Part to choose</th></tr></thead><tbody>
<tr><td>Taxable, total remittances in the year within ₹5 lakh</td><td>The small-amount part (old Part A). No CA certificate.</td></tr>
<tr><td>Taxable, and you hold a lower or nil deduction certificate from the tax officer</td><td>The part that quotes the officer's certificate (old Part B).</td></tr>
<tr><td>Taxable, above ₹5 lakh</td><td>The part based on the CA's Form 146 (old Part C). Most NRO repatriations.</td></tr>
<tr><td>Not taxable in India</td><td>The non-taxable declaration (old Part D), if your bank asks for one.</td></tr>
</tbody></table></div>
<h2>Step 2: if Form 146 is needed, add your CA first</h2>
<ol><li>Log in and open the section for authorised partners (often called "My CA").</li><li>Add the CA using their membership number and assign them Form 146.</li><li>The CA prepares and uploads Form 146 from their own login. You receive an email when it is submitted.</li><li>Accept the Form 146 from your worklist if the portal asks you to. Note its acknowledgement number.</li></ol>
<h2>Step 3: file Form 145</h2>
<ol><li>Go to e-File, then Income Tax Forms, then File Income Tax Forms.</li><li>Choose Form 145. Select the part from Step 1.</li><li>Fill remitter, recipient and remittance details. For the Form 146 part, enter the acknowledgement number; most details then fill in from the certificate.</li><li>Check that amount, currency, recipient and purpose match Form 146 and your bank's Form A2 exactly.</li><li>Submit and e-verify (Aadhaar OTP, net banking, or a digital signature). NRIs without Aadhaar usually use a DSC or the EVC options available to them.</li><li>Download the acknowledgement PDF. That is what your bank needs.</li></ol>
<h2>Errors we see every week</h2>
<ul><li>Wrong part chosen. The portal won't let you switch after submission; you file again.</li><li>Rupee amount on Form 145 differs from Form 146 by a few rupees because of a different exchange rate.</li><li>Beneficiary name spelt differently from the bank form.</li><li>Form 145 filed before the CA's Form 146 was accepted, so the acknowledgement can't be linked.</li></ul>
<h2>Can it be withdrawn?</h2>
<p>Yes. The portal allows withdrawal of a filed form within a limited window if the remittance has not been made. After that, file a fresh one.</p>
<p>We prepare Form 145 with you on a short screen-share or WhatsApp call, free, matched to the Form 146 we issue. <a href="{get-started}">Book it here</a>.</p>
"""),
    dict(slug="15ca-15cb-charges", h1="15CA 15CB charges in 2026: what Form 145 and 146 should cost",
         desc="What CAs and online services charge for Form 15CA/15CB (now Form 145/146) in 2026, what is included, hidden extras to watch for, and our all-in price.",
         read="5 min", body="""
<p>There is no official fee for Form 145 or Form 146. The government charges nothing to file Form 145, and a CA sets their own fee for Form 146. That is why quotes range from a few hundred rupees to over ₹10,000 for the same certificate.</p>
<h2>Typical prices in November 2026</h2>
<div class="table-wrap"><table class="compare"><thead><tr><th>Provider type</th><th>Typical fee</th><th>Usually included</th></tr></thead><tbody>
<tr><td>Local CA, walk-in</td><td>₹1,500 to ₹10,000+</td><td>Form 146 only; Form 145 sometimes extra</td></tr>
<tr><td>Online CA platforms</td><td>₹2,999 to ₹5,000 + GST</td><td>Form 146 and Form 145; bank forms often not</td></tr>
<tr><td>Bank-tied CAs</td><td>₹2,000 to ₹6,000</td><td>Form 146; you deal with the bank yourself</td></tr>
<tr><td><b>{brand}</b></td><td><b>Form 145 free. Form 146 ₹999 incl. GST (₹1,499 for property, inheritance, capital gains)</b></td><td>Form 146, Form 145, Form A2, bank request letter, checklist, free corrections</td></tr>
</tbody></table></div>
<p class="muted small">Market ranges are from published price pages we checked in November 2026 and quotes reported to us by clients. They change often.</p>
<h2>What should be included</h2>
<ul><li>Form 146 with a valid UDIN</li><li>Form 145 filed (or prepared with you) and matched to Form 146</li><li>Tax computation where capital gains or DTAA are involved</li><li>Form A2 with the correct purpose code and your bank's request letter</li><li>Free corrections if the bank raises a query on the certificate</li></ul>
<h2>Extras to ask about before you pay</h2>
<ul><li>"Per certificate" vs "per remittance": two transfers to two accounts can mean two certificates.</li><li>GST: 18% on top can turn ₹2,999 into ₹3,539.</li><li>Capital gains computation charged separately.</li><li>Rework fees if the bank rejects the pack.</li><li>Courier and notarisation, which should be at cost.</li></ul>
<h2>Is cheaper riskier?</h2>
<p>Not if the CA is practising, the UDIN verifies on the ICAI site, and the provider fixes bank queries free. Our price is low because Form 145/146 is all we do, in volume, with checklists for every bank. See our <a href="{pricing}">full pricing</a>.</p>
"""),
    dict(slug="tds-on-nri-property-sale", h1="TDS on NRI property sale in 2026: rates, lower TDS and refunds",
         desc="How much TDS a buyer must deduct when an NRI sells property in India, effective rates with surcharge and cess, how to reduce it with a lower TDS certificate, and getting excess back.",
         read="9 min", body="""
<p>When a resident buys property from an NRI, the buyer must deduct tax at source before paying. Unlike a resident seller's flat 1%, the deduction for an NRI seller is on the capital gain at full rates, and in practice many buyers deduct on the entire sale price. On a ₹1 crore sale that can mean ₹13 lakh or more held back.</p>
<h2>Effective TDS rates for NRI sellers</h2>
<div class="table-wrap"><table><thead><tr><th>Type of gain</th><th>Sale price up to ₹50 lakh</th><th>₹50 lakh to ₹1 crore</th><th>₹1 crore to ₹2 crore</th></tr></thead><tbody>
<tr><td>Long-term (held over 24 months), 12.5%</td><td class="num">13.00%</td><td class="num">14.30%</td><td class="num">14.95%</td></tr>
<tr><td>Short-term (24 months or less), 30% slab</td><td class="num">31.20%</td><td class="num">34.32%</td><td class="num">35.88%</td></tr>
</tbody></table></div>
<p class="muted small">Base rate plus surcharge (10% above ₹50 lakh, 15% above ₹1 crore; surcharge on long-term gains is capped at 15%) plus 4% health and education cess. Surcharge bands apply to income; the table uses sale price as a simple guide. For short-term gains above ₹2 crore the surcharge, and so the rate, is higher.</p>
<h2>What the buyer must do</h2>
<ul><li>Get a TAN (a PAN is not enough for buying from an NRI).</li><li>Deduct TDS before paying you and deposit it with the government.</li><li>File the quarterly non-resident TDS return and give you a TDS certificate.</li></ul>
<p>Buyers who don't do this face interest, penalties and disallowance, which is why many deduct on the full price "to be safe".</p>
<h2>How to reduce the TDS: lower deduction certificate</h2>
<p>If your actual gain is much smaller than the sale price, apply to the tax officer for a lower or nil deduction certificate before the sale is registered. The officer certifies a rate based on your real gain, and the buyer deducts only that. Read the full process in our <a href="{lower-tds}">lower TDS certificate guide</a>.</p>
<h2>Already over-deducted? Claim it back</h2>
<ol><li>Check the TDS appears in your Form 26AS / AIS against your PAN.</li><li>Compute the actual capital gain, with exemptions for reinvestment in a residential house or specified bonds if you used them.</li><li>File your Indian income tax return for that year. The excess is refunded to your Indian bank account, usually within a few months.</li></ol>
<h2>Then repatriate</h2>
<p>Once tax is settled, sale proceeds in your NRO account can go abroad up to USD 1 million per financial year with Form 145 and Form 146. See <a href="{property}">repatriating property sale proceeds</a>.</p>
<p>Our ₹1,499 (incl. GST) property package includes the capital gains computation, Form 146, Form 145 and the bank pack, and flags excess TDS for refund. <a href="{get-started}">Get a free check</a>.</p>
"""),
    dict(slug="lower-tds-certificate-nri", h1="Lower TDS certificate for NRIs: cut TDS before you sell",
         desc="How NRIs apply for a lower or nil TDS deduction certificate (formerly Form 13 / section 197) before selling property or receiving income in India: documents, timeline and savings.",
         read="7 min", body="""
<p>A lower deduction certificate is an order from the income tax officer telling the payer (your property buyer, tenant or bank) to deduct tax at a lower rate, or not at all. For NRIs selling property it is the single biggest money-saver, because it stops lakhs being locked up as excess TDS until a refund arrives.</p>
<div class="note">Under the old Act this was the section 197 certificate, applied for in Form 13. The Income-tax Act, 2025 carried the facility forward with new section and form numbers. The process on the TRACES portal is the same.</div>
<h2>When it is worth applying</h2>
<ul><li>Selling property where your real capital gain is much lower than the sale price (high purchase cost, inherited property with a high fair value, reinvestment planned).</li><li>Rental or interest income where a DTAA rate, or your total income, means less tax than the default TDS.</li></ul>
<h2>How to apply</h2>
<ol><li>Log in to TRACES with your PAN as a taxpayer.</li><li>Fill the lower deduction application with estimated income for the year, details of the payer (buyer's name, PAN, TAN) and the transaction.</li><li>Upload supporting documents: sale agreement, purchase deed, capital gains computation, cost of improvement proof, last returns.</li><li>The officer may ask questions; reply on the portal.</li><li>The certificate is issued online, naming the buyer and the rate. Give it to the buyer before payment.</li></ol>
<h2>Timeline</h2>
<p>The law gives the officer 30 days from a complete application. In practice plan for three to six weeks, and apply as soon as the sale agreement is signed.</p>
<h2>Documents checklist</h2>
<ul><li>PAN, passport, overseas address proof</li><li>Draft or signed sale agreement with the buyer's PAN and TAN</li><li>Purchase deed or inheritance papers, and cost of improvements</li><li>Capital gains computation signed by a CA</li><li>Income tax returns for the last three years, if filed</li></ul>
<h2>Example</h2>
<p>An NRI sells a flat for ₹1.5 crore bought for ₹1.1 crore in 2016. Without a certificate the buyer may deduct about ₹22 lakh (14.95% of ₹1.5 crore). With a certificate based on the actual gain, deduction may be closer to ₹6 lakh. The ₹16 lakh difference stays with the seller instead of waiting for a refund.</p>
<p class="muted small">Example for illustration only; your figures depend on dates, costs and exemptions.</p>
<p>We prepare the application and the computation as part of our property service. <a href="{get-started}">Ask for a quote</a>.</p>
"""),
    dict(slug="purpose-codes-for-remittance", h1="RBI purpose codes for outward remittance: which code NRIs should use",
         desc="What the purpose code on Form A2 is, the codes NRIs and businesses use most often for remittances from India, and how a wrong code gets a transfer held.",
         read="6 min", body="""
<p>Every outward remittance from India carries an RBI purpose code: a letter S followed by four digits on Form A2 or your bank's online form. It tells the bank and the RBI why the money is leaving. A code that doesn't match the nature of payment on Form 145 and Form 146 is one of the top reasons banks hold a transfer.</p>
<h2>Codes NRIs use most often</h2>
<div class="table-wrap"><table><thead><tr><th>Code</th><th>Used for</th></tr></thead><tbody>
<tr><td class="num">S1301</td><td>Remittance by non-residents towards family maintenance and savings. Most banks use this for NRO repatriation of savings, interest and rent.</td></tr>
<tr><td class="num">S1302</td><td>Personal gifts and donations</td></tr>
<tr><td class="num">S1303</td><td>Donations to religious and charitable institutions abroad</td></tr>
<tr><td class="num">S1306</td><td>Payment or refund of taxes</td></tr>
<tr><td class="num">S0305</td><td>Travel for education, including fees and living expenses (residents under LRS)</td></tr>
</tbody></table></div>
<p class="muted small">Codes are from the RBI's list of purpose codes for outward remittances. Banks map their own online menus to these codes and occasionally prefer a different code for the same transaction, especially for property sale proceeds and inheritance. Always follow your bank's instruction; we confirm the code with your bank's checklist on every case.</p>
<h2>Business payments</h2>
<p>Companies paying foreign vendors use codes from the services groups: software and IT services, consulting, advertising, royalties and licence fees, freight and so on. The code must match the nature of payment certified in Form 146, which also decides the TDS rate and whether DTAA relief applies. Send us the invoice and we tell you the code and tax position.</p>
<h2>How the code connects to Form 145 and 146</h2>
<ul><li>Form 146 records the nature of the remittance and the tax treatment.</li><li>Form 145 carries the purpose code and nature from Form 146.</li><li>Form A2 at the bank carries the same code.</li></ul>
<p>All three must say the same thing. That is the first check we run on every pack.</p>
"""),
]
NEW_SEO = {"nro-to-nre-transfer": "NRO to NRE transfer: limit, documents, Form 145/146 (2026)",
           "how-to-file-form-145-online": "How to file Form 145 (15CA) online: step by step 2026",
           "15ca-15cb-charges": "15CA 15CB charges 2026: Form 145/146 fees compared",
           "tds-on-nri-property-sale": "TDS on NRI property sale 2026: rates and lower TDS",
           "lower-tds-certificate-nri": "Lower TDS certificate for NRIs (Form 13): how to apply",
           "purpose-codes-for-remittance": "RBI purpose codes for outward remittance (S1301 etc.)"}

GUIDES = GUIDES + NEW_GUIDES


GUIDE_SEO = {**NEW_SEO, '15ca-15cb-replaced-by-form-145-146': '15CA & 15CB are now Form 145 & 146: what changed (2026)', 'how-nris-repatriate-money-from-india': 'How NRIs repatriate money from India (2026 guide)', 'nri-property-sale-repatriation': 'NRI property sale: repatriate sale proceeds from India', 'repatriate-inheritance-nri': 'Inherited money for NRIs: tax and repatriation', 'why-banks-reject-remittances': 'Why banks reject remittances: 7 Form 145/146 mistakes'}

# ---- Batch 2 guides (30 Nov 2026) and topic groups for the guides hub ----
from guides_more import MORE_GUIDES, CATEGORIES as GUIDE_CATS, EXISTING_CATS, COMPLEX_SLUGS  # noqa: E402
for _g in GUIDES:
    _g.setdefault("cat", EXISTING_CATS.get(_g["slug"], "basics"))
for _g in MORE_GUIDES:
    _g.setdefault("date", "2026-11-30")
    GUIDE_SEO[_g["slug"]] = _g["seo"]
GUIDES = GUIDES + MORE_GUIDES

# ---- Batch 3 guides, extra countries and city pages (1 Dec 2026) ----
from guides_batch3 import BATCH3_GUIDES, BATCH3_COMPLEX  # noqa: E402
from locations import EXTRA_COUNTRIES, register_locations  # noqa: E402
for _g in BATCH3_GUIDES:
    _g.setdefault("date", "2026-12-01")
    GUIDE_SEO[_g["slug"]] = _g["seo"]
GUIDES = GUIDES + BATCH3_GUIDES
COMPLEX_SLUGS = COMPLEX_SLUGS | BATCH3_COMPLEX
COUNTRIES = COUNTRIES + EXTRA_COUNTRIES

# ---- Batch 4 guides: residents and businesses paying abroad (20 Dec 2026) ----
from guides_batch4 import BATCH4_GUIDES, BATCH4_CATEGORY  # noqa: E402
for _g in BATCH4_GUIDES:
    _g.setdefault("date", "2026-12-20")
    GUIDE_SEO[_g["slug"]] = _g["seo"]
GUIDES = GUIDES + BATCH4_GUIDES
GUIDE_CATS = GUIDE_CATS + [BATCH4_CATEGORY]


def lead_form(L, heading="Get your Form 145 and Form 146", sub="Free check of what your bank needs. A specialist calls or WhatsApps you within one working day.",
              purpose="", lead_type="nri", fid="lead", show_bank=True, extra="", download=False, button="Get my free check", short=False):
    opts = lambda items, sel="": "".join(f'<option{" selected" if i == sel else ""}>{_h.escape(i)}</option>' for i in items)  # noqa: E731
    bank_opts = "".join(f"<option>{_h.escape(n)}</option>" for _, n in BANKS) + "<option>Other bank</option>"
    bank_field = f"""<div><label for="{fid}-bank">Your bank in India</label><select id="{fid}-bank" name="bank"><option value="">Select</option>{bank_opts}</select></div>""" if show_bank else ""
    if short:
        return f"""<form class="form-card lead-form" id="{fid}" novalidate{' data-download' if download else ''}>
  <h2 class="form-title">{heading}</h2><p class="muted small" style="margin:0">{sub}</p>
  <input type="hidden" name="lead_type" value="{lead_type}"><input type="hidden" name="purpose" value="{_h.escape(purpose)}">
  <div class="hp" aria-hidden="true"><label for="{fid}-website">Website</label><input id="{fid}-website" name="website" tabindex="-1" autocomplete="off"></div>
  <div class="form-grid">
    {extra}
    <div><label for="{fid}-name">Full name</label><input id="{fid}-name" name="name" autocomplete="name" required></div>
    <div><label for="{fid}-phone">Phone / WhatsApp</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" placeholder="+44 7700 900123"></div>
    <div class="full"><label for="{fid}-email">Email (optional)</label><input id="{fid}-email" name="email" type="email" autocomplete="email"></div>
    <div class="full"><label class="consent"><input type="checkbox" required checked> I agree to be contacted by phone, WhatsApp or email about my request.</label></div>
    <div class="full"><button class="btn btn-primary" type="submit" data-label="{button}">{button}</button></div>
  </div>
  <div class="form-msg" role="status" aria-live="polite"></div>
</form>"""
    return f"""<form class="form-card lead-form" id="{fid}" novalidate>
  <h2 class="form-title">{heading}</h2>
  <p class="muted small" style="margin:0">{sub}</p>
  <input type="hidden" name="lead_type" value="{lead_type}">
  <div class="hp" aria-hidden="true"><label for="{fid}-website">Website</label><input id="{fid}-website" name="website" tabindex="-1" autocomplete="off"></div>
  <div class="form-grid">
    <div class="full"><label for="{fid}-name">Full name</label><input id="{fid}-name" name="name" autocomplete="name" required></div>
    <div><label for="{fid}-phone">Phone / WhatsApp</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" placeholder="+1 555 123 4567"></div>
    <div><label for="{fid}-email">Email</label><input id="{fid}-email" name="email" type="email" autocomplete="email"></div>
    <div><label for="{fid}-country">You live in</label><select id="{fid}-country" name="country"><option value="">Select</option>{opts(RES_COUNTRIES)}</select></div>
    <div><label for="{fid}-purpose">Money is from</label><select id="{fid}-purpose" name="purpose"><option value="">Select</option>{opts(PURPOSES, purpose)}</select></div>
    <div><label for="{fid}-amount">Approximate amount</label><select id="{fid}-amount" name="amount_band"><option value="">Select</option>{opts(AMOUNTS)}</select></div>
    {bank_field}
    {extra}
    <div class="full"><label for="{fid}-message">Anything else? (optional)</label><textarea id="{fid}-message" name="message" placeholder="e.g. Sold a flat in Pune in October, ₹1.2 crore in NRO, want to send to the UK"></textarea></div>
    <div class="full"><label class="consent"><input type="checkbox" required checked> I agree to be contacted by phone, WhatsApp or email about my request. We never share your details.</label></div>
    <div class="full"><button class="btn btn-primary" type="submit" data-label="{button}">{button}</button></div>
  </div>
  <div class="form-msg" role="status" aria-live="polite"></div>
</form>"""


def faq_block(items):
    return '<div class="faq">' + "".join(f"<details><summary>{_h.escape(q)}</summary><div><p>{a}</p></div></details>" for q, a in items) + "</div>"


def cta_band(L, text="Sending money out of India? Start with a free check.", button="Get started"):
    import build as b
    return f"""<section class="band-ink"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between">
<div><h2 style="margin:0">{text}</h2><p style="margin:.4em 0 0">Free Form 145. Form 146 with full bank paperwork from ₹999 incl. GST. Certificate in 24 to 48 hours.</p></div>
<div class="btn-row"><a class="btn btn-primary" href="{L('get-started')}">{button}</a><a class="btn btn-ghost" style="color:#fff;border-color:rgba(255,255,255,.4)" href="{b.wa_link()}" target="_blank" rel="noopener">WhatsApp +91 78900 00890</a></div>
</div></section>"""


def cert_mock():
    return """<div aria-hidden="true">
<div class="cert"><div class="cert-head"><b>Form 146</b><span class="pill">CA certificate</span></div>
<dl><dt>Remitter</dt><dd>NRO A/c · PAN ABCPE••••K</dd><dt>Nature</dt><dd>Sale of residential property</dd><dt>Amount</dt><dd>₹1,20,00,000</dd><dt>DTAA</dt><dd>India–UK · TRC on file</dd><dt>UDIN</dt><dd>26•••••••BKXQ1234</dd></dl>
<p style="margin:12px 0 0;display:flex;justify-content:space-between;align-items:center"><span class="muted small">Example only</span><span class="stamp">Certified</span></p></div>
<div class="cert"><div class="cert-head"><b>Form 145</b><span class="pill pill-accent">Filed free</span></div>
<dl><dt>Acknowledgement</dt><dd>1452627••••••</dd><dt>Bank</dt><dd>Form A2 · purpose code checked</dd><dt>Status</dt><dd>Ready for bank</dd></dl></div>
</div>"""


def register(b):
    page = b.page

    # ---------------- Home ----------------
    def home(L):
        uc_cards = "".join(f'<a class="card" href="{L("repatriate/" + u["slug"])}"><h3>{u["short"]}</h3><p class="muted">{u["intro"][:120].rsplit(" ",1)[0]}…</p><span class="more">See documents and steps →</span></a>' for u in USE_CASES[:6])
        bank_chips = "".join(f'<a href="{L("banks/" + s)}">{_h.escape(n)}</a>' for s, n in BANKS)
        country_chips = "".join(f'<a href="{L("send-money-from-india-to/" + c["slug"])}">{c["short"]}</a>' for c in COUNTRIES)
        guide_cards = "".join(f'<a class="card" href="{L("guides/" + g["slug"])}"><span class="pill">{g["read"]} read</span><h3 style="margin-top:10px">{g["h1"]}</h3><span class="more">Read guide →</span></a>' for g in GUIDES[:3])
        return f"""
<section class="hero"><div class="wrap hero-grid">
<div>
  <p class="eyebrow">For NRIs and businesses sending money out of India</p>
  <h1>Form 145 &amp; Form 146, done for you<span class="was">The new Form 15CA and 15CB, with your bank paperwork included</span></h1>
  <p class="lead">Free Form 145 filing. A CA-signed Form 146 certificate with every bank document you need, from ₹999 incl. GST. Your money moves from your NRO account to your account abroad, without a trip to India.</p>
  <ul class="ticks"><li>Certificate in 24 to 48 hours once documents are in</li><li>Any bank, any amount, any country</li><li>Lowest legal tax: DTAA rates, correct capital gains, excess TDS reclaimed</li><li>Also for residents and businesses paying abroad: <a href="{L('guides/form-145-146-payment-to-foreign-vendor')}">foreign vendors</a>, <a href="{L('guides/form-145-146-software-saas-payment')}">software</a>, <a href="{L('guides/form-145-146-loan-repayment-abroad')}">loan repayment</a></li></ul>
  <div class="btn-row"><a class="btn btn-primary" href="{L('get-started')}">Get my free check</a><a class="btn btn-ghost" href="{L('talk-to-ca')}">Talk to a CA</a></div>
  {country_picker(L)}
  <a class="initiative" style="margin-top:18px;display:inline-flex" href="{L('about')}"><span>An initiative of</span>{logo_img(b, 40, eager=True)}</a>
</div>
{cert_mock()}
</div></section>

<section style="padding-block:28px"><div class="wrap">{quick_actions(L)}</div></section>

<section><div class="wrap">
  <p class="eyebrow">What you need</p>
  <h2>Two forms, one bank submission</h2>
  <div class="grid g3" style="margin-top:20px">
    <a class="card" href="{L('form-145')}"><span class="pill pill-accent">Free</span><h3 style="margin-top:10px">Form 145 (was 15CA)</h3><p class="muted">Your online declaration on the income tax portal before money goes abroad. We prepare and file it with you at no charge.</p><span class="more">About Form 145 →</span></a>
    <a class="card" href="{L('form-146')}"><span class="pill">From ₹999</span><h3 style="margin-top:10px">Form 146 (was 15CB)</h3><p class="muted">The Chartered Accountant's certificate of the nature of the money, the tax and the TDS rate, with a UDIN your bank can verify.</p><span class="more">About Form 146 →</span></a>
    <a class="card" href="{L('send-money-abroad')}"><span class="pill">Included</span><h3 style="margin-top:10px">Bank paperwork</h3><p class="muted">Form A2 with the right purpose code, your bank's request letter and a document pack that matches both forms exactly.</p><span class="more">Send money abroad →</span></a>
  </div>
</div></section>

{why_us(b, L)}
{testimonials(b)}
<section><div class="wrap">
  <p class="eyebrow">How it works</p>
  <h2>From NRO account to your account abroad in five steps</h2>
  <ol class="steps" style="margin-top:20px">
    <li><b>Tell us</b>Fill the short form or WhatsApp us. Free check of what your bank needs.</li>
    <li><b>Share documents</b>Upload on WhatsApp or email. A specialist tells you exactly what is missing.</li>
    <li><b>CA certifies</b>A practising CA computes the tax and issues Form 146 with UDIN.</li>
    <li><b>Form 145 filed</b>We file Form 145 with you on the portal, matched to the certificate.</li>
    <li><b>Bank sends money</b>You submit the pack; your bank remits to your overseas account.</li>
  </ol>
</div></section>

<section><div class="wrap">
  <p class="eyebrow">Where is the money from?</p>
  <h2>Repatriation help for every situation</h2>
  <div class="grid g3" style="margin-top:20px">{uc_cards}</div>
</div></section>

<section class="band"><div class="wrap grid g2" style="align-items:start">
  <div>
    <p class="eyebrow">Banks</p><h2>We work with every bank</h2>
    <p class="muted">Same forms, different checklists. We keep each bank's current remittance forms and know what its branches ask for.</p>
    <div class="bank-chips">{bank_chips}</div>
    <p style="margin-top:14px"><a class="btn btn-ghost btn-sm" href="{L('bank-forms')}">Get bank checklists and forms</a></p>
  </div>
  <div>
    <p class="eyebrow">Countries</p><h2>Send money to wherever you live</h2>
    <p class="muted">DTAA rates, tax residency certificates and home-country reporting, handled for each country.</p>
    <div class="bank-chips">{country_chips}</div>
  </div>
</div></section>

<section><div class="wrap">
  <p class="eyebrow">Pricing</p><h2>Simple, near-free pricing</h2>
  <div class="price-grid" style="margin-top:20px">{price_cards(L)}</div>
</div></section>

<section class="band"><div class="wrap">
  <p class="eyebrow">Guides</p><h2>Understand it before you send it</h2>
  <div class="grid g3" style="margin-top:20px">{guide_cards}</div>
  <p style="margin-top:16px"><a href="{L('guides')}">All guides →</a></p>
</div></section>

<section><div class="wrap grid g2" style="align-items:start">
  <div><p class="eyebrow">FAQ</p><h2>Questions NRIs ask us most</h2>{faq_block(FAQS[:6])}<p style="margin-top:16px"><a href="{L('faq')}">All questions →</a></p></div>
  <div class="sticky-side">{lead_form(L, fid="home")}</div>
</div></section>
"""
    page(slug="", title="Form 145 & 146 (new 15CA/15CB) online | Form 145 free",
         desc="Form 145 and Form 146 (formerly 15CA/15CB) for NRIs, residents and businesses paying abroad. Form 145 filed free; CA-signed Form 146 with bank paperwork from ₹999 in 24-48 hours.",
         h1="Form 145 & Form 146", body=home, priority="1.0",
         schema=[b.faq_schema(FAQS[:6]), b.service_schema("Form 145 and Form 146 for foreign remittance", "Free Form 145 filing and CA-certified Form 146 with bank paperwork for NRI repatriation and outward remittances.", 999, "")])

    # ---------------- Form 145 ----------------
    f145_faq = [FAQS[0], FAQS[1], ("Can I file Form 145 myself?", "Yes, from your own PAN login on the income tax e-filing portal. Most errors come from mismatches with Form 146 and the bank form, which is why we prepare it with you for free."),
                ("Is Form 145 needed for NRE transfers?", FAQS[8][1])]
    page(slug="form-145", nav="form-145", title="Form 145 (old 15CA): who files it, parts & free online filing (2026)",
         desc="Form 145 is the new Form 15CA under the Income-tax Rules 2026. Who must file it, the parts, documents needed and free filing support for NRIs and businesses.",
         h1="Form 145", crumbs=[], body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Formerly Form 15CA</p>
<h1>Form 145: the remittance declaration, filed free</h1>
<p class="lead">Form 145 is the online declaration the person sending money abroad files on the income tax portal. Since 1 April 2026 it replaces Form 15CA. Banks will not release most taxable remittances without its acknowledgement.</p>
<div class="btn-row"><a class="btn btn-primary" href="{L('get-started')}">File my Form 145 free</a><a class="btn btn-ghost" href="{L('form-146-checker')}">Do I also need Form 146?</a></div>
</div>{cert_mock()}</div></section>
<section><div class="wrap article-grid"><div class="prose">
<h2>Who files Form 145?</h2>
<p>The <b>remitter</b>: the person or business sending money to a non-resident or to their own account abroad. For an NRI moving money from an NRO account, that is the NRI. For a company paying a foreign vendor, that is the company.</p>
<h2>When is it needed?</h2>
<ul><li>Any remittance of money that is chargeable to tax in India, such as sale proceeds, rent, interest, dividends, fees or royalties.</li><li>Large taxable remittances also need a CA certificate in <a href="{L('form-146')}">Form 146</a> first.</li><li>Payments on the specified exempt list, and transfers from NRE/FCNR accounts, usually need no Form 145.</li></ul>
<h2>Which part do you fill?</h2>
<p>Like the old 15CA, Form 145 has different parts depending on the case. Broadly:</p>
<div class="table-wrap"><table><thead><tr><th>Your situation</th><th>What applies</th></tr></thead><tbody>
<tr><td>Taxable, within the small-amount threshold</td><td>Short declaration, no CA certificate</td></tr>
<tr><td>You hold a tax officer's lower or nil deduction order</td><td>Declaration quoting that order</td></tr>
<tr><td>Taxable, above the threshold</td><td>Declaration based on the CA's Form 146</td></tr>
<tr><td>Not chargeable to tax</td><td>Declaration of non-taxable nature (if the bank needs it)</td></tr>
</tbody></table></div>
<p class="muted small">We pick the right part for you; the portal will not let you change it after submission.</p>
<h2>Documents for Form 145</h2>
<ul><li>PAN and e-filing portal login (we guide you through adding us as an authorised CA)</li><li>Details of the person receiving the money and their bank abroad</li><li>Amount in foreign currency and rupees, and the nature/purpose of the payment</li><li>Form 146 acknowledgement number, where a CA certificate is needed</li></ul>
<h2>Common Form 145 errors</h2>
<p>The amount, currency or beneficiary differs from Form 146; the wrong part is chosen; or an old 15CA template is used. Read <a href="{L('guides/why-banks-reject-remittances')}">why banks reject remittances</a>.</p>
<h2>Questions</h2>{faq_block(f145_faq)}
</div><aside class="sticky-side">{lead_form(L, heading="File Form 145 free", fid="f145")}</aside></div></section>
{cta_band(L)}""", schema=[b.faq_schema(f145_faq), b.service_schema("Form 145 filing (formerly Form 15CA)", "Free preparation and filing of Form 145 remittance declarations for NRIs and businesses.", 0, "form-145")])

    # ---------------- Form 146 ----------------
    f146_faq = [FAQS[2], FAQS[12], FAQS[4], FAQS[9], ("Will my bank accept a Form 146 from you?", "Yes. Form 146 is a statutory certificate signed by a practising CA with a UDIN. Banks accept it from any practising CA; we also format the pack to each bank's checklist.")]
    page(slug="form-146", nav="form-146", title="Form 146 (old 15CB) CA certificate online from ₹999, 24-48 hrs",
         desc="Form 146 is the new Form 15CB: a practising CA's certificate for foreign remittances. CA-signed with UDIN in 24-48 hours, from ₹999 with full bank paperwork.",
         h1="Form 146", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Formerly Form 15CB</p>
<h1>Form 146: the CA certificate your bank asks for</h1>
<p class="lead">Form 146 is a Chartered Accountant's certificate that confirms what the money is, how much tax is due, and the TDS rate, including any DTAA benefit. It replaced Form 15CB from 1 April 2026. We issue it with a UDIN in 24 to 48 hours, with every bank document included, for ₹999.</p>
<div class="btn-row"><a class="btn btn-primary" href="{L('get-started')}">Get my Form 146</a><a class="btn btn-ghost" href="{L('pricing')}">See pricing</a></div>
</div>{cert_mock()}</div></section>
<section><div class="wrap article-grid"><div class="prose">
<h2>What the CA certifies</h2>
<ul><li>Name and details of the remitter and the person receiving the money</li><li>The nature of the remittance and whether it is taxable in India</li><li>The tax computation and the rate of TDS, under the Act or under the DTAA, whichever is better for you</li><li>Whether tax has been deducted or paid, with challan details</li></ul>
<h2>When you need it</h2>
<p>When the money is taxable and the amount is above the threshold, banks ask for Form 146 before Form 145 can be filed. Common cases: <a href="{L('repatriate/property-sale-proceeds')}">property sale proceeds</a>, <a href="{L('repatriate/rental-income')}">rent</a>, <a href="{L('repatriate/nro-account-balance')}">NRO interest</a>, <a href="{L('repatriate/shares-mutual-funds')}">capital gains on shares</a> and <a href="{L('repatriate/business-payments')}">business payments to foreign vendors</a>. Not sure? Read <a href="{L('guides/do-i-need-form-146')}">Do I need Form 146?</a></p>
<h2>DTAA: paying less tax, legally</h2>
<p>India has tax treaties with over 90 countries. With a Tax Residency Certificate from your country and Form 10F, interest, dividends and some fees can be taxed at the treaty rate instead of the higher domestic rate. We apply it on the certificate wherever you qualify.</p>
<h2>Documents we need</h2>
<ul><li>PAN, passport or OCI card</li><li>NRO bank statement and the source documents (sale deed, rent agreement, will, capital gains statement, invoice)</li><li>TDS certificates and AIS/Form 26AS</li><li>Tax Residency Certificate and Form 10F, if claiming DTAA</li><li>Beneficiary bank details abroad</li></ul>
<h2>Why choose us over a local CA</h2>
<ul><li>Remittance is all we do, so certificates match bank checklists the first time</li><li>Form 145 filing and bank paperwork included, not extra</li><li>WhatsApp updates in your time zone; no office visits</li><li>Free corrections if your bank raises a query on our certificate</li></ul>
<h2>Questions</h2>{faq_block(f146_faq)}
</div><aside class="sticky-side">{lead_form(L, heading="Get your Form 146", fid="f146")}</aside></div></section>
{cta_band(L)}""", schema=[b.faq_schema(f146_faq), b.service_schema("Form 146 CA certificate (formerly Form 15CB)", "CA-signed Form 146 certificate with UDIN and complete bank paperwork for outward remittances.", 999, "form-146")])

    # ---------------- 15CA/15CB legacy keyword page ----------------
    legacy_faq = [FAQS[1], ("Will my bank still accept Form 15CA/15CB?", "Not for remittances from 1 April 2026. Banks need Form 145 and Form 146 under the new Act. If your bank's form still says 15CA/15CB, it means the new forms."),
                  FAQS[3]]
    page(slug="15ca-15cb", title="15CA 15CB online for NRIs: now Form 145 & 146 | " + b.SITE_NAME,
         desc="Looking for Form 15CA and 15CB? From 1 April 2026 they are Form 145 and Form 146. Free 15CA (Form 145) filing and 15CB (Form 146) CA certificate from ₹999.",
         h1="15CA and 15CB", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">15CA 15CB online</p>
<h1>Looking for 15CA and 15CB? They are now Form 145 and Form 146</h1>
<p class="lead">From 1 April 2026, Form 15CA became <a href="{L('form-145')}">Form 145</a> and Form 15CB became <a href="{L('form-146')}">Form 146</a>. Same job, new names under the Income-tax Act, 2025. We have been preparing these certificates for NRIs for years under both names.</p>
<div class="btn-row"><a class="btn btn-primary" href="{L('get-started')}">Get my 15CA/15CB done</a></div>
</div>{cert_mock()}</div></section>
<section><div class="wrap prose">
<h2>Old name, new name</h2>
<div class="table-wrap"><table><thead><tr><th>You searched for</th><th>Your bank now needs</th><th>Price with us</th></tr></thead><tbody>
<tr><td>Form 15CA</td><td>Form 145</td><td>Free</td></tr><tr><td>Form 15CB (CA certificate)</td><td>Form 146</td><td>From ₹999 with bank paperwork</td></tr></tbody></table></div>
<p>Read the full explainer: <a href="{L('guides/15ca-15cb-replaced-by-form-145-146')}">15CA and 15CB are now Form 145 and Form 146</a>.</p>
<h2>Questions</h2>{faq_block(legacy_faq)}
</div></section>{cta_band(L)}""", schema=[b.faq_schema(legacy_faq)], priority="0.9")

    # ---------------- How it works ----------------
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": "How to repatriate money from India with Form 145 and Form 146",
             "totalTime": "P5D", "step": [{"@type": "HowToStep", "position": i + 1, "name": n, "text": t} for i, (n, t) in enumerate([
                 ("Request a free check", "Tell us where the money is from, how much, which bank and where you live."),
                 ("Share documents", "Send PAN, NRO statement and source documents over WhatsApp or email."),
                 ("CA issues Form 146", "A practising Chartered Accountant computes the tax and issues Form 146 with UDIN."),
                 ("File Form 145", "Form 145 is filed on the income tax portal matched to the certificate."),
                 ("Bank remits", "Submit Form 145, Form 146 and Form A2 to your bank, which sends the money abroad.")])]}
    page(slug="how-it-works", title="How it works: repatriate money from India in 5 steps | " + b.SITE_NAME,
         desc="The five steps from your NRO account to your overseas account: free check, documents, Form 146 by a CA, Form 145 filing, bank remittance. Timelines included.",
         h1="How it works", body=lambda L: f"""
<section class="hero"><div class="wrap"><p class="eyebrow">How it works</p><h1>Your money abroad in about a week</h1><p class="lead prose">Most delays come from missing documents, not from the tax work. Here is exactly what happens, and how long each step takes.</p></div></section>
<section><div class="wrap">
<ol class="steps">
<li><b>Free check · 10 minutes</b>Fill the form or WhatsApp us. We tell you which forms your case and your bank need.</li>
<li><b>Documents · your pace</b>Send PAN, NRO statement and source documents. We send a checklist made for your case.</li>
<li><b>Form 146 · 24 to 48 hours</b>A practising CA computes the tax, applies DTAA and issues the certificate with UDIN.</li>
<li><b>Form 145 · same day</b>Filed on the portal from your login with our help, matched line for line.</li>
<li><b>Bank · 2 to 5 working days</b>You submit the pack; your bank sends the money to your overseas account.</li>
</ol>
<div class="grid g3" style="margin-top:32px">
<div class="card"><h3>We never touch your money</h3><p class="muted">Your bank remits directly from your account to your account. We only do the paperwork.</p></div>
<div class="card"><h3>Never share passwords</h3><p class="muted">We will never ask for internet banking passwords or OTPs. Portal access is through the official authorised-CA route.</p></div>
<div class="card"><h3>Originals, only if needed</h3><p class="muted">If your bank insists on signed originals, we arrange pick-up or courier at actual cost.</p></div>
</div></div></section>{cta_band(L)}""", schema=[howto])

    # ---------------- Pricing ----------------
    pricing_faq = [FAQS[3], ("Why is it so cheap?", f"{b.BRAND} is built by NRIs for NRIs. We keep the certificate near cost so that every NRI can repatriate legally and without stress, and we earn on optional services such as tax returns and complex advisory."),
                   ("Are there hidden charges?", "No. Anything outside the standard package, such as notarisation, apostille or a lower TDS certificate application, is quoted and agreed before we start.")]
    page(slug="pricing", nav="pricing", title="Pricing: Form 145 free, Form 146 from ₹999 | " + b.SITE_NAME,
         desc="Form 145 filing free. Form 146 with bank paperwork ₹999, or ₹1,499 for property sale and capital gains cases. ₹499 via partner banks. No hidden fees.",
         h1="Pricing", body=lambda L: f"""
<section class="hero"><div class="wrap"><p class="eyebrow">Pricing</p><h1>Near-free, and the same quality for everyone</h1><p class="lead prose">No pay-what-you-like guessing. One clear price for the certificate and all the bank paperwork, and an upfront quote for anything unusual.</p></div></section>
<section><div class="wrap"><div class="price-grid">{price_cards(L)}</div>
<div class="callout" style="margin-top:18px"><b>How we compare.</b> Online CA services we checked in November 2026 publish ₹2,999 to ₹5,000 + GST per remittance for the same Form 145 + Form 146 package, and none offer Form 145 free.</div>
<p class="muted small" style="margin-top:14px">Prices in Indian rupees, exclusive of GST where applicable. Courier, notarisation, apostille, digital signature and stamp duty for gift deeds are charged at actual cost.</p>
<h2 style="margin-top:40px">Add-ons</h2>
<div class="table-wrap"><table><thead><tr><th>Service</th><th>Price</th></tr></thead><tbody>
<tr><td>Capital gains computation for property or shares</td><td>Quoted upfront, typically included for single-property cases</td></tr>
<tr><td>Lower or nil TDS certificate application (before a property sale)</td><td>Quoted upfront</td></tr>
<tr><td>Indian income tax return for NRIs (claim back excess TDS)</td><td>Quoted upfront</td></tr>
<tr><td>Business plans: monthly Form 145/146 for overseas vendor payments</td><td>Fixed monthly fee, <a href="{L('get-started')}">ask for a quote</a></td></tr>
</tbody></table></div>
<h2 style="margin-top:40px">Questions</h2>{faq_block(pricing_faq)}
</div></section>{cta_band(L)}""", schema=[b.faq_schema(pricing_faq), b.service_schema("Form 146 CA certificate with bank paperwork", "Form 146 with Form 145 filing and bank paperwork.", 999, "pricing")])

    # ---------------- Send money abroad hub ----------------
    page(slug="send-money-abroad", nav="send-money-abroad", title="Send money abroad from India (NRO repatriation) | " + b.SITE_NAME,
         desc="Send money from India to your overseas account: NRO repatriation up to USD 1 million a year, Form 145/146, Form A2 and bank paperwork, for every situation.",
         h1="Send money abroad", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Repatriation</p><h1>Send your money from India to your account abroad</h1>
<p class="lead">Rent, sale proceeds, inheritance, savings: NRIs can move up to USD 1 million every financial year from NRO accounts once tax is settled. We prepare every document so your bank says yes the first time.</p>
<div class="btn-row"><a class="btn btn-primary" href="{L('get-started')}">Start my transfer paperwork</a></div></div>{cert_mock()}</div></section>
<section><div class="wrap"><h2>Choose your situation</h2><div class="grid g3" style="margin-top:16px">
{''.join(f'<a class="card" href="{L("repatriate/" + u["slug"])}"><h3>{u["short"]}</h3><p class="muted">{u["intro"]}</p><span class="more">Documents and steps →</span></a>' for u in USE_CASES)}
</div></div></section>
<section class="band"><div class="wrap"><h2>Choose your country</h2><div class="bank-chips" style="margin-top:12px">
{''.join(f'<a href="{L("send-money-from-india-to/" + c["slug"])}">Send money to {c["name"]}</a>' for c in COUNTRIES)}</div></div></section>
{cta_band(L)}""", priority="0.9")

    # ---------------- Use case pages ----------------
    UC_GUIDES = {
        "property-sale-proceeds": ["nri-property-sale-repatriation", "tds-on-nri-property-sale", "lower-tds-certificate-nri", "sell-inherited-property-nri", "documents-required-form-145-146"],
        "rental-income": ["usd-1-million-repatriation-limit", "dtaa-trc-form-10f-nri", "nri-tds-refund", "documents-required-form-145-146"],
        "inheritance": ["repatriate-inheritance-nri", "sell-inherited-property-nri", "usd-1-million-repatriation-limit", "documents-required-form-145-146"],
        "nro-account-balance": ["nro-to-nre-transfer", "nro-vs-nre-repatriation", "lrs-vs-nro-usd-1-million-limit", "repatriate-pension-pf-nri", "dtaa-trc-form-10f-nri"],
        "shares-mutual-funds": ["nri-shares-mutual-funds-repatriation", "nri-tds-refund", "dtaa-trc-form-10f-nri"],
        "gift-family-maintenance": ["gift-from-parents-to-nri", "lrs-vs-nro-usd-1-million-limit", "oci-foreign-citizen-repatriation"],
        "business-payments": ["form-145-146-foreign-vendor-payments", "do-i-need-form-146", "purpose-codes-for-remittance", "dtaa-trc-form-10f-nri"],
    }
    _gh = {g["slug"]: g["h1"] for g in GUIDES}

    def uc_guides(L, slug):
        items = "".join(f'<li><a href="{L("guides/" + s)}">{_gh[s]}</a></li>' for s in UC_GUIDES.get(slug, []) if s in _gh)
        return f"<h2>Read more</h2><ul>{items}</ul>" if items else ""

    for u in USE_CASES:
        purpose_map = {"property-sale-proceeds": PURPOSES[0], "rental-income": PURPOSES[1], "inheritance": PURPOSES[2], "nro-account-balance": PURPOSES[3],
                       "shares-mutual-funds": PURPOSES[4], "gift-family-maintenance": PURPOSES[5], "business-payments": PURPOSES[6]}
        lt = "business" if u["slug"] == "business-payments" else "nri"

        def body(L, u=u, lt=lt):
            pts = "".join(f"<li>{p}</li>" for p in u["points"])
            return f"""
<section class="hero"><div class="wrap"><p class="eyebrow">Repatriate · {u['short']}</p><h1>{u['title']}</h1><p class="lead prose">{u['intro']}</p>
<div class="btn-row"><a class="btn btn-primary" href="#lead-{u['slug']}">Get a free check</a><a class="btn btn-ghost" href="{b.wa_link('Hi, I need Form 146 for ' + (u['short'][0].lower() + u['short'][1:] if u['short'][1:2].islower() else u['short']))}" target="_blank" rel="noopener">WhatsApp us</a></div></div></section>
<section><div class="wrap article-grid"><div class="prose">
<h2>What we handle</h2><ul>{pts}</ul>
<h2>The process</h2>
<ol><li>Free check of your documents and your bank's checklist.</li><li>CA computes the tax and issues <a href="{L('form-146')}">Form 146</a> with UDIN.</li><li><a href="{L('form-145')}">Form 145</a> filed free, matched to the certificate.</li><li>Form A2 and bank letter prepared; you submit, the bank remits.</li></ol>
<h2>Price</h2><p>Form 145 free. Form 146 with bank paperwork {'₹1,499 including the tax computation' if u['slug'] in ('property-sale-proceeds','inheritance','business-payments','shares-mutual-funds') else '₹999'}. Anything extra is quoted before we start. <a href="{L('pricing')}">See pricing</a>.</p>
<h2>Questions</h2>{faq_block(u['faq'])}
{uc_guides(L, u['slug'])}
</div><aside class="sticky-side" id="lead-{u['slug']}">{lead_form(L, purpose=purpose_map.get(u['slug'], ''), lead_type=lt, fid='uc')}</aside></div></section>{cta_band(L)}"""
        page(slug="repatriate/" + u["slug"], nav="send-money-abroad", title=f"{u['title']} | Form 145/146",
             desc=(u["intro"][:150].rsplit(" ", 1)[0] + "…"), h1=u["title"], crumb=u["short"], crumbs=[("Send money abroad", "send-money-abroad")],
             body=body, schema=[b.faq_schema(u["faq"]), b.service_schema(u["title"], u["intro"], 999, "repatriate/" + u["slug"])], priority="0.8")

    # ---------------- Country pages ----------------
    for c in COUNTRIES:
        cfaq = [(f"How do I send money from my NRO account to {c['name']}?", f"Get Form 146 from a CA, file Form 145, and submit both with Form A2 to your Indian bank. The bank converts rupees to {c['cur']} and sends it to your account in {c['name']}. Up to USD 1 million per financial year can go from NRO balances."),
                (f"Can I use the India–{c['short']} tax treaty?", f"India has a Double Taxation Avoidance Agreement with {c['short'].replace('the ', '')}. With a Tax Residency Certificate from {c['name']} and Form 10F, interest, dividends and some fees can be taxed at the lower treaty rate on your Form 146."),
                ("How long does it take?", FAQS[4][1])]

        def body(L, c=c, cfaq=cfaq):
            return f"""
<section class="hero"><div class="wrap hero-grid"><div><p class="eyebrow">India to {c['short']}</p>
<h1>Send money from India to {c['name']}</h1>
<p class="lead">Move your NRO balance, rent or property sale proceeds from India to your {c['cur']} account in {c['name']}. We prepare Form 145, Form 146 and your bank's paperwork, and apply the India–{c['short'].replace('the ','')} tax treaty where it helps.</p>
<div class="btn-row"><a class="btn btn-primary" href="#lead-c">Get a free check</a></div></div>{cert_mock()}</div></section>
<section><div class="wrap article-grid"><div class="prose">
<h2>What you need</h2><ul><li>Form 146 from a practising CA, with DTAA rate if you have a Tax Residency Certificate from {c['name']}</li><li>Form 145 filed on the income tax portal (free with us)</li><li>Form A2 and your bank's remittance request</li><li>Your {c['cur']} account details: account number or IBAN, SWIFT/BIC, bank address</li></ul>
<h2>Tax at home in {c['name']}</h2><p>{c['note']} This is general information; check with your {c['tax']} tax adviser for your own filing.</p>
<h2>Limits</h2><p>Up to USD 1 million per financial year from NRO accounts, including sale proceeds and inheritance. NRE and FCNR balances can be sent freely.</p>
<h2>Getting a good exchange rate</h2><p>Banks quote a card rate. For larger transfers, ask your relationship manager for a better rate before you submit, and compare with the reference rate on the day.</p>
<h2>Questions</h2>{faq_block(cfaq)}
<p>Related: <a href="{L('repatriate/property-sale-proceeds')}">property sale proceeds</a> · <a href="{L('repatriate/rental-income')}">rental income</a> · <a href="{L('guides/how-nris-repatriate-money-from-india')}">step-by-step guide</a></p>
</div><aside class="sticky-side" id="lead-c">{lead_form(L, fid='ct')}</aside></div></section>{cta_band(L)}"""
        page(slug="send-money-from-india-to/" + c["slug"], nav="send-money-abroad", title=f"Send money from India to {c['name']} (NRO to {c['cur']}) | Form 145/146",
             desc=f"Repatriate NRO funds, rent or property sale proceeds from India to {c['name']}. Form 145 free, Form 146 from ₹999 with DTAA, bank paperwork included.",
             h1=f"Send money from India to {c['name']}", crumb=c["short"], crumbs=[("Send money abroad", "send-money-abroad")], body=body,
             schema=[b.faq_schema(cfaq)], priority="0.7")

    # ---------------- Banks ----------------
    page(slug="banks", nav="banks", title="Form 145/146 for every bank: HDFC, ICICI, SBI, Axis | " + b.SITE_NAME,
         desc="Bank-wise Form 145 and Form 146 help for outward remittance: Axis, HDFC, ICICI, SBI, Kotak, IDFC FIRST, Bank of Baroda, DBS, HSBC, Standard Chartered and more.",
         h1="Banks", body=lambda L: f"""
<section class="hero"><div class="wrap"><p class="eyebrow">Banks</p><h1>Form 145 and Form 146 for your bank</h1><p class="lead prose">The forms are the same everywhere, but every bank has its own request letter, A2 format and checklist. Pick your bank to see what it asks for.</p></div></section>
<section><div class="wrap grid g3">{''.join(f'<a class="card" href="{L("banks/" + s)}"><h3>{_h.escape(n)}</h3><p class="muted">Outward remittance documents, Form A2 and Form 145/146 for {_h.escape(n)} NRO accounts.</p><span class="more">See checklist →</span></a>' for s, n in BANKS)}</div>
<p class="muted small" style="margin-top:16px">Bank names are used only to describe which bank's paperwork we prepare. {b.BRAND} is independent and not affiliated with these banks unless stated.</p></div></section>
<section class="band"><div class="wrap grid g2" style="align-items:center"><div><h2>Are you a bank?</h2><p class="muted">Refer customers who need Form 145/146 and we return them with a complete, bank-ready pack at ₹499. No change to your remittance relationship with the customer.</p><a class="btn btn-primary" href="{L('bank-partners')}">Bank partnerships</a></div></div></section>""", priority="0.8")

    BANK_SHORT = {"sbi": "SBI", "hsbc": "HSBC", "dbs-bank": "DBS Bank", "standard-chartered": "Standard Chartered"}
    for s, n in BANKS:
        sn = BANK_SHORT.get(s, n)
        bfaq = [(f"Where do I get the {sn} outward remittance form?", f"Branches and internet banking use {sn}'s own outward remittance request together with Form A2. Formats change, so request the current {sn} set on our bank forms page and we send it with a checklist of what to attach."),
                (f"When does {sn} ask for Form 145 and Form 146 (15CA/15CB)?", f"When the money going abroad could be taxable in India: repatriating NRO balances (rent, property sale, FD interest, inheritance), and payments by residents or businesses to someone abroad, such as a foreign vendor, consultant, software licence or interest. Form 145 is the online declaration; Form 146 is the CA certificate, needed above ₹5 lakh where the payment is taxable."),
                (f"Do residents sending money abroad from {sn} need Form 145/146?", "Personal remittances under the Liberalised Remittance Scheme (education, travel, gifts, family maintenance) usually need only Form A2 and the LRS declaration. Payments that are income for the person abroad usually need Form 145/146. Branches sometimes ask anyway; we tell you which applies before you submit."),
                (f"What documents does {sn} need for an NRO outward remittance?", f"Typically Form 145 acknowledgement, Form 146 CA certificate, Form A2, {sn}'s own remittance request or letter, PAN, and proof of the source of funds. Branches can ask for more on large amounts; we prepare the full pack."),
                (f"Can I send money abroad from {sn} without visiting the branch?", "In most cases yes, through internet banking, email from your registered address or your relationship manager. If originals are required, we arrange pick-up or courier."),
                ("How much does it cost?", FAQS[3][1])]

        def body(L, n=n, sn=sn, bfaq=bfaq):
            e, es = _h.escape(n), _h.escape(sn)
            return f"""
<section class="hero"><div class="wrap"><p class="eyebrow">{es} outward remittance</p><h1>{es} outward remittance form, Form A2 and Form 145/146</h1>
<p class="lead prose">Sending money abroad from {e}? Here is the form set {es} asks for, how to fill Form A2 without a rejection, and when you also need Form 145 and Form 146 (formerly 15CA/15CB). Form 145 is free with us; the CA certificate starts at {b.PRICE_STD} incl. GST.</p>
<div class="btn-row"><a class="btn btn-primary" href="{L('bank-forms')}">Get the {es} forms</a><a class="btn btn-ghost" href="{b.wa_link()}" target="_blank" rel="noopener">Ask on WhatsApp</a></div></div></section>
<section><div class="wrap article-grid"><div class="prose">
<h2>The {es} outward remittance form set</h2>
<ul><li><b>{es} outward remittance request</b> (the bank's own application or NRO repatriation letter)</li><li><b>Form A2</b>: the FEMA application with the RBI purpose code</li><li><b>Form 145</b> acknowledgement from the income tax portal, if the payment can be taxable in India</li><li><b>Form 146</b> CA certificate with UDIN, above ₹5 lakh where the payment is taxable</li><li>PAN, passport or OCI card (NRIs), and KYC as on your {es} account</li><li>Source-of-funds documents: sale deed, rent agreement, will, FD or interest certificates, vendor invoice</li><li>Beneficiary details abroad: account number or IBAN, SWIFT/BIC, bank name and address</li></ul>
<div class="note">Branch checklists change. We confirm {es}'s current requirement with you before submission.</div>
<h2>How to fill the {es} remittance form and Form A2</h2>
<ol><li><b>Remitter details:</b> name exactly as on your {es} account, PAN, address and the account to debit (NRO, NRE or savings).</li><li><b>Amount and currency:</b> state the foreign currency amount, or the rupee amount to convert. Do not round it differently from Form 145/146.</li><li><b>Purpose code:</b> pick the RBI code that matches the money, for example family maintenance, property sale proceeds or a service payment. A wrong code is the most common reason for a return. See our <a href="{L('guides/purpose-codes-for-remittance')}">purpose code guide</a>.</li><li><b>Beneficiary:</b> full name and address, account number or IBAN, SWIFT/BIC, and the bank's address. Add the intermediary bank only if the receiving bank asked for it.</li><li><b>Declarations:</b> sign the FEMA declaration and, for residents, the LRS declaration that this year's total stays within USD 250,000. NRO repatriation has its own USD 1 million per year limit.</li><li><b>Attach</b> the Form 145 acknowledgement and Form 146 certificate when they apply, with the same amount, purpose and beneficiary as on Form A2.</li></ol>
<h2>When {es} asks for Form 145 and Form 146</h2>
<p><b>NRIs:</b> almost always when repatriating from an NRO account, whether it is rent, property sale proceeds, FD interest, a pension or an inheritance. <b>Residents and businesses:</b> when the payment is income for the person abroad, for example a foreign vendor, consultant or software licence, interest, or royalty. Most personal LRS remittances by residents (education, travel, gifts, family maintenance) need only Form A2. Not sure? Use the free <a href="{L('form-146-checker')}">30-second Form 146 checker</a>.</p>
<h2>Tips for a smooth {es} transfer</h2>
<ul><li>Use the same name spelling on every form as on your {es} account.</li><li>Ask your relationship manager for the exchange rate on large amounts before submitting.</li><li>Keep the SWIFT copy (MT103) the bank gives you; your overseas bank may ask for it.</li></ul>
<h2>Questions</h2>{faq_block(bfaq)}
</div><aside class="sticky-side" id="lead-b">{lead_form(L, fid='bk')}</aside></div></section>{cta_band(L)}"""
        page(slug="banks/" + s, nav="banks", title=f"{sn} Outward Remittance Form, A2 & Form 145/146 (2026)",
             desc=f"{sn} outward remittance form set, how to fill Form A2, and when {sn} asks for Form 145/146 (old 15CA/15CB). Get the forms free; CA certificate from ₹999.",
             h1=f"{sn} outward remittance form, Form A2 and Form 145/146", crumb=n, crumbs=[("Banks", "banks")], body=body, schema=[b.faq_schema(bfaq)], priority="0.7")

    # ---------------- Bank partners ----------------
    page(slug="bank-partners", title="Bank partnerships: Form 145/146 for your NRI customers | " + b.SITE_NAME,
         desc="For banks and NRI desks: refer customers who need Form 145 and Form 146. Bank-ready packs at ₹499 in 24-48 hours, with no change to your remittance.",
         h1="Bank partnerships", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid"><div><p class="eyebrow">For banks, NRI desks and wealth teams</p>
<h1>Stop losing remittances to paperwork</h1>
<p class="lead">Customers drop off when they hear "get a 15CB from a CA". Refer them to us and they come back with a complete, bank-ready Form 145, Form 146 and A2 pack in 24 to 48 hours.</p>
<ul class="ticks"><li>₹499 per certificate for bank-referred customers</li><li>Your checklist and formats, every time</li><li>We never handle the remittance or approach your customer for other banking</li><li>Single point of contact for your branches and RMs</li></ul></div>
{lead_form(L, heading="Talk to our partnerships team", sub="Tell us about your bank or branch network. We reply within one working day.", lead_type="bank_partner", fid="bp", show_bank=False)}</div></section>
<section><div class="wrap grid g3">
<div class="card"><h3>Higher conversion</h3><p class="muted">Customers who would have parked money in NRO complete their remittance with you.</p></div>
<div class="card"><h3>Fewer reworks</h3><p class="muted">Certificates match your checklist, so operations spend less time on queries.</p></div>
<div class="card"><h3>Simple to start</h3><p class="muted">A referral link and a WhatsApp line for RMs. No integration needed to begin.</p></div>
</div></section>""", priority="0.6")

    # ---------------- Guides ----------------
    def guide_card(L, g):
        return f'<a class="card" href="{L("guides/" + g["slug"])}"><span class="pill">{g["read"]} read</span><h3 style="margin-top:10px">{g["h1"]}</h3><p class="muted">{g["desc"]}</p><span class="more">Read →</span></a>'

    def guides_hub(L):
        jump = " · ".join(f'<a href="#{c}">{n}</a>' for c, n, _ in GUIDE_CATS)
        secs = ""
        for c, n, d in GUIDE_CATS:
            cards = "".join(guide_card(L, g) for g in GUIDES if g["cat"] == c)
            secs += f'<section id="{c}"><div class="wrap"><h2>{n}</h2><p class="muted">{d}</p><div class="grid g3" style="margin-top:16px">{cards}</div></div></section>'
        return f"""
<section class="hero"><div class="wrap"><p class="eyebrow">Guides</p><h1>NRI repatriation guides</h1><p class="lead prose">{len(GUIDES)} plain-English guides on Form 145 and Form 146 (formerly 15CA and 15CB), moving money out of India, property, inheritance and tax. Written by our CA desk, reviewed {b.REVIEWED}.</p>
<p class="small" style="margin-top:12px">Jump to: {jump}</p></div></section>
{secs}
<section><div class="wrap"><div class="callout"><b>Not sure where to start?</b> Try the free <a href="{L('form-146-checker')}">30-second Form 146 checker</a>, or <a href="{L('get-started')}">send us your case</a> and we will tell you exactly what your bank needs. Form 145 is free; Form 146 from {b.PRICE_STD} incl. GST.</div></div></section>"""

    hub_list = {"@context": "https://schema.org", "@type": "ItemList", "name": "NRI repatriation guides",
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": b.abs_url("guides/" + g["slug"]), "name": g["h1"]} for i, g in enumerate(GUIDES)]}
    page(slug="guides", nav="guides", title="NRI guides: Form 145, Form 146 (15CA/15CB) and repatriation | " + b.SITE_NAME,
         desc="Plain-English guides on Form 145 and Form 146 (15CA/15CB), NRO repatriation, the USD 1 million limit, property sale, inheritance, DTAA, TDS refunds and more.",
         h1="Guides", body=guides_hub, schema=[hub_list], priority="0.8")

    import re as _re

    def fill(txt, L):
        for k, v in {"{get-started}": L("get-started"), "{banks}": L("banks"), "{pricing}": L("pricing"), "{lower-tds}": L("guides/lower-tds-certificate-nri"),
                     "{property}": L("repatriate/property-sale-proceeds"), "{brand}": b.BRAND, "{price_std}": b.PRICE_STD,
                     "{price_complex}": b.PRICE_COMPLEX}.items():
            txt = txt.replace(k, v)
        txt = _re.sub(r"\{g:([a-z0-9-]+)\}", lambda m: L("guides/" + m.group(1)), txt)
        return _re.sub(r"\{p:([a-z0-9/-]+)\}", lambda m: L(m.group(1)), txt)

    for g in GUIDES:
        faqs = [(q, a) for q, a in g.get("faqs", [])]

        def body(L, g=g, faqs=faqs):
            txt = fill(g["body"], L)
            same = [o for o in GUIDES if o["slug"] != g["slug"] and o["cat"] == g["cat"]]
            other = [o for o in GUIDES if o["slug"] != g["slug"] and o["cat"] != g["cat"]]
            rel = (same + other)[:6]
            related = "".join(f'<li><a href="{L("guides/" + o["slug"])}">{o["h1"]}</a></li>' for o in rel)
            faq_html = f'<h2>Quick answers</h2>{faq_block([(q, fill(a, L)) for q, a in faqs])}' if faqs else ""
            complex_case = g["slug"] in COMPLEX_SLUGS
            price = (f"Form 146 with bank paperwork is {b.PRICE_COMPLEX} incl. GST for property, inheritance and capital gains cases"
                     if complex_case else f"Form 146 with bank paperwork is from {b.PRICE_STD} incl. GST")
            wa = b.wa_link("Hi, I read your guide: " + g["h1"] + ". Can you help with my case?")
            return f"""
<section><div class="wrap article-grid" style="padding-top:20px"><article class="prose">
<p class="eyebrow">Guide</p><h1>{g['h1']}</h1>
<p class="meta">By the {b.BRAND.removeprefix('The ')} CA desk · Reviewed {b.REVIEWED} · {g['read']} read</p>
{txt}
{faq_html}
<div class="callout" style="margin-top:28px"><b>Need this done for you?</b> Form 145 is free and {price}. We check your case and your bank's checklist free before you pay.
<div class="btn-row" style="margin-top:12px"><a class="btn btn-primary" href="{L('get-started')}">Get a free check</a><a class="btn btn-ghost" href="{wa}" target="_blank" rel="noopener">WhatsApp us</a></div></div>
<h2>Related guides</h2><ul>{related}</ul>
<p><a href="{L('guides')}">All {len(GUIDES)} guides →</a></p>
<p class="muted small">General information, not advice for your specific situation. Rules change; we update these guides when they do.</p>
</article><aside class="sticky-side">{lead_form(L, fid='gd')}</aside></div></section>"""
        gp = dict(slug="guides/" + g["slug"], h1=g["h1"], desc=g["desc"], date=g.get("date", "2026-11-25"))
        sch = [b.article_schema(gp)] + ([b.faq_schema([(q, _re.sub(r"\{[a-z]+:[^}]+\}|\{[a-z_-]+\}", "", a)) for q, a in faqs])] if faqs else [])
        page(slug="guides/" + g["slug"], nav="guides", title=GUIDE_SEO.get(g["slug"], g["h1"]) + " | " + b.SITE_NAME, desc=g["desc"], h1=g["h1"], crumb="Guide",
             crumbs=[("Guides", "guides")], body=body, schema=sch, priority="0.7")

    # ---------------- FAQ ----------------
    page(slug="faq", nav="faq", title="Form 145 & Form 146 FAQ (15CA/15CB questions answered) | " + b.SITE_NAME,
         desc="Answers to the most common questions about Form 145, Form 146, 15CA/15CB, NRO repatriation limits, DTAA, timelines, pricing and bank rejections.",
         h1="FAQ", body=lambda L: f"""
<section class="hero"><div class="wrap"><p class="eyebrow">FAQ</p><h1>Form 145 and Form 146 questions, answered</h1></div></section>
<section><div class="wrap article-grid"><div class="prose" style="max-width:none">{faq_block(FAQS)}</div><aside class="sticky-side">{lead_form(L, heading="Ask us anything", fid="fq")}</aside></div></section>""",
         schema=[b.faq_schema(FAQS)], priority="0.8")

    # ---------------- Get started ----------------
    page(slug="get-started", title="Get started: free check for Form 145 / 146 | " + b.SITE_NAME,
         desc="Tell us where your money is from and where it is going. A remittance specialist calls or WhatsApps you within one working day. Form 145 free, Form 146 ₹999.",
         h1="Get started", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid" style="align-items:start"><div>
<p class="eyebrow">Get started</p><h1>Tell us about your transfer</h1>
<p class="lead">Two minutes now saves days later. We check what your bank needs, tell you the documents and the price, and only then start.</p>
<ul class="ticks"><li>Reply within one working day (IST), often within the hour</li><li>Talk to a real person on WhatsApp or phone</li><li>No payment until you approve the quote</li></ul>
<div class="card" style="margin-top:20px"><h3>Prefer to talk?</h3><p>Call or WhatsApp <a href="tel:{b.PHONE_TEL}">{b.PHONE}</a><br>Email <a href="mailto:{b.EMAIL}">{b.EMAIL}</a><br>Monday to Saturday, 9 am to 9 pm IST</p></div>
</div>{lead_form(L, fid="gs")}</div></section>""", priority="0.9")

    # ---------------- About ----------------
    page(slug="about", title=f"About {b.BRAND} | {b.SITE_NAME}",
         desc=f"{b.BRAND} is built by NRIs for NRIs: near-free Form 145/146 and repatriation help, run with independent practising Chartered Accountants.",
         h1="About", body=lambda L: f"""
<section class="hero"><div class="wrap"><p style="margin:0 0 12px">{logo_img(b, 90)}</p><p class="eyebrow">About us</p><h1>By NRIs, for NRIs</h1><p class="lead prose">{b.BRAND} started because getting your own money out of India was harder than it should be. Local CAs charged what they liked, banks bounced forms, and NRIs abroad had no one to call at a sensible hour.</p></div></section>
<section><div class="wrap prose">
<h2>What we believe</h2><ul><li>Repatriating your own money legally should be close to free.</li><li>Every NRI deserves the same quality of help, whatever the amount.</li><li>Tax should be the lowest the law allows, never more and never less.</li></ul>
<h2>How we work</h2><p>Our remittance specialists handle documents and bank checklists. Certificates in Form 146 are issued by independent practising Chartered Accountants with UDIN. We never hold, route or convert your money: your bank sends it directly to your account abroad.</p>
<h2>Where we are</h2><p><b>Corporate office:</b> {b.STREET_ADDRESS} {b.POSTAL_CODE}<br><b>Registered office:</b> {b.REGISTERED_OFFICE}</p><p>Serving NRIs in the USA, UK, Canada, Australia, the Gulf, Singapore, Europe and beyond.</p>
</div></section>{why_us(b, L)}{cta_band(L)}""", priority="0.5")

    # ---------------- Legal ----------------
    legal = {
        "privacy": ("Privacy policy", f"""<p class="muted small">Last updated 27 November 2026.</p>
<p>This policy explains how {_who(b)} ("we") handles personal data collected through {b.SITE_NAME}, WhatsApp, phone and email. It is written to meet the Digital Personal Data Protection Act, 2023 and the DPDP Rules, 2025, and, for visitors in the UK and EU, the UK and EU GDPR.</p>
<h2>What we collect</h2><ul><li>Details you type into our forms: name, phone/WhatsApp number, email, country of residence, purpose and amount band of the remittance, your bank, and any message.</li><li>Documents you send us for your case: PAN, passport or OCI card, bank statements, sale deeds, wills, tax certificates, Tax Residency Certificate and similar.</li><li>How you reached us: the page you landed on, the referring website and campaign tags (utm codes).</li><li>If you accept analytics cookies: anonymous usage data through Google Analytics and the Meta pixel. We do not load these until you agree.</li></ul>
<h2>Why we use it (purpose and legal basis)</h2><ul><li>To assess your case, prepare Form 145, Form 146 and bank paperwork, and contact you about it. This is the service you asked for, and you give consent when you submit a form.</li><li>To share documents with the practising Chartered Accountant who certifies your case.</li><li>To meet professional and legal record-keeping duties under Indian tax law.</li><li>To measure which pages and campaigns help people, only with your consent.</li></ul>
<h2>Who processes data for us</h2><p>We use a small number of service providers, each bound to use the data only for us: Supabase (secure database for enquiries), Zoho Mail (email), WhatsApp Business by Meta (messaging), Cloudflare (website hosting and security), and, with your consent, Google Analytics and Meta. Some of these store data outside India; we use providers with recognised security standards. We never sell or rent your data.</p>
<h2>What we never do</h2><ul><li>Sell or rent your data, or use it for unrelated marketing</li><li>Ask for internet banking passwords or OTPs</li><li>Hold or move your money</li></ul>
<h2>How long we keep it</h2><ul><li>Enquiries that do not become cases: deleted within 24 months of the last contact.</li><li>Case documents and certificates: kept for 8 years, the period Indian tax law expects records to be available, then deleted.</li></ul>
<h2>Your rights</h2><p>You can ask to see, correct, update or erase your data, withdraw consent, or nominate someone to act for you, subject to legal retention duties. Write to <!--email_off-->{b.EMAIL}<!--/email_off-->. We reply within 30 days.</p>
<h2>Grievance officer</h2><p>{_grievance(b)}. If you are not satisfied with our reply, you can approach the Data Protection Board of India.</p>
<h2>Cookies</h2><p>The site works without cookies. Analytics and advertising cookies are set only after you click "Accept" on the cookie notice, and you can change your mind by clearing your browser's site data.</p>"""),
        "terms": ("Terms of use", f"""<p>By using {b.SITE_NAME} you agree to these terms.</p><h2>Our service</h2><p>We prepare documentation for outward remittances. Certificates are issued by independent practising Chartered Accountants based on the information and documents you provide. You are responsible for their accuracy and completeness.</p>
<h2>Fees</h2><p>Fees are as shown on the <a href="/pricing/">pricing page</a> (all prices include GST) or as quoted to you in writing before work starts. Third-party costs such as courier, notarisation or apostille are charged at actuals and agreed upfront. Refunds follow our <a href="/refund-policy/">refund and cancellation policy</a>.</p><h2>Limits</h2><p>Your bank decides whether and when to process a remittance. We are not liable for bank delays, exchange rates or decisions of tax authorities.</p><h2>Contact</h2><p>{b.EMAIL}</p>"""),
        "refund-policy": ("Refund and cancellation policy", f"""<p class="muted small">Last updated 27 November 2026.</p>
<p>We want you to pay only for work that helps you. This policy applies to fees paid to {_who(b)} for Form 145, Form 146 and remittance paperwork.</p>
<h2>Before work starts</h2><p>If you cancel before our CA desk starts on your case, we refund 100% of the fee.</p>
<h2>After work starts, before the certificate is issued</h2><p>If you cancel after we have started reviewing documents or computing tax, but before Form 146 is issued, we refund 50% of the fee.</p>
<h2>After the certificate is issued</h2><p>Once a Form 146 is issued with a UDIN, the fee is not refundable, because the certificate is generated and recorded with the tax department and ICAI. If your bank raises a query on our certificate, we correct it free of charge.</p>
<h2>If we cannot help</h2><p>If we find that your case cannot be certified (for example the documents do not support the remittance), we refund the full fee.</p>
<h2>Third-party costs</h2><p>Courier, notarisation, apostille and government fees already paid on your behalf are not refundable.</p>
<h2>How refunds are paid</h2><p>Refunds go back to the original payment method within 7 working days of approval. Ask for a refund at <!--email_off-->{b.EMAIL}<!--/email_off--> or on WhatsApp {b.PHONE}.</p>"""),
        "disclaimer": ("Disclaimer", f"""<p>The information on this website is general guidance on Indian tax and foreign exchange rules for remittances, last reviewed {b.REVIEWED}. It is not tax, legal or financial advice for your situation. Laws, rates and bank requirements change. {b.BRAND} is not a bank or an authorised dealer and does not hold, route or convert customer funds. Bank names are used only to describe which bank's paperwork we prepare and do not imply affiliation unless stated.</p>"""),
    }
    for s, (t, body_html) in legal.items():
        page(slug=s, title=f"{t} | {b.SITE_NAME}", desc=f"{t} for {b.SITE_NAME}, an initiative of {b.BRAND}, which prepares Form 145 and Form 146 for NRIs and businesses.", h1=t,
             body=f'<section><div class="wrap prose"><h1>{t}</h1>{body_html}</div></section>', priority="0.2")

    register_extra(b)


    page(slug="form-146-checker", title="Do I need Form 146? Free 30-second checker | " + b.SITE_NAME,
         desc="Answer four questions to find out whether your remittance from India needs Form 145, Form 146, both or neither, and what it will cost.",
         h1="Form 146 checker", priority="0.8", body=lambda L: f"""
<section class="hero"><div class="wrap article-grid" style="align-items:start"><div class="prose">
<p class="eyebrow">Free checker</p><h1>Do I need Form 145 or Form 146?</h1>
<p class="lead">Four questions, 30 seconds. You get the forms your bank will ask for and the price, before you share any details.</p>
<form class="checker" id="checker" novalidate>
<fieldset><legend>1. Which account is the money in?</legend>
<label><input type="radio" name="acct" value="nro" checked> NRO account, or any ordinary Indian savings account</label>
<label><input type="radio" name="acct" value="nre"> NRE or FCNR account</label>
<label><input type="radio" name="acct" value="biz"> It's a business paying a foreign vendor</label></fieldset>
<fieldset><legend>2. Where did the money come from?</legend>
<label><input type="radio" name="src" value="std" checked> Rent, interest, pension, dividends or savings</label>
<label><input type="radio" name="src" value="cg"> Sale of property, shares or mutual funds</label>
<label><input type="radio" name="src" value="inh"> Inheritance</label>
<label><input type="radio" name="src" value="gift"> A gift from a resident family member's own taxed savings</label></fieldset>
<fieldset><legend>3. How much will you send this financial year (April to March)?</legend>
<label><input type="radio" name="amt" value="big" checked> More than ₹5 lakh</label>
<label><input type="radio" name="amt" value="small"> ₹5 lakh or less</label></fieldset>
<fieldset><legend>4. Do you have a lower or nil TDS certificate from the tax officer for this money?</legend>
<label><input type="radio" name="order" value="no" checked> No, or not sure</label>
<label><input type="radio" name="order" value="yes"> Yes</label></fieldset>
<button class="btn btn-primary" type="submit">Show my answer</button>
<div class="checker-result" id="checker-result" role="status" aria-live="polite" hidden></div>
</form>
<p class="muted small" style="margin-top:16px">A guide based on the general rules; your bank's checklist can be stricter. We confirm your exact case free before you pay. Prices include GST.</p>
</div><aside class="sticky-side">{lead_form(L, fid="ck", heading="Prefer a person to check?", sub="A specialist confirms your case on WhatsApp or a call, free.")}</aside></div></section>""")

    page(slug="404", noindex=True, title="Page not found | " + b.SITE_NAME, desc="This page has moved. Find Form 145 and Form 146 (formerly 15CA/15CB) help for NRIs on Form145Form146.com.", h1="Not found",
         body=lambda L: f'<section class="hero"><div class="wrap prose"><h1>We could not find that page</h1><p class="lead">It may have moved when 15CA/15CB became Form 145/146.</p><div class="btn-row"><a class="btn btn-primary" href="{L("")}">Go to home</a><a class="btn btn-ghost" href="{L("get-started")}">Get a free check</a></div></div></section>')


def _who(b):
    return (b.LEGAL_ENTITY + f" (operating {b.SITE_NAME} as {b.BRAND})") if b.LEGAL_ENTITY else b.BRAND


def _grievance(b):
    name = b.GRIEVANCE_OFFICER or "Our grievance officer"
    return f"{_h.escape(name)} can be reached at <!--email_off-->{b.EMAIL}<!--/email_off--> (subject line \"Privacy grievance\") or {b.PHONE}"


def price_cards(L):
    return f"""
<div class="price"><span class="pill pill-accent">Always free</span><h3>Form 145</h3><div class="amt">₹0</div><ul><li>Right part chosen for your case</li><li>Filed with you on the income tax portal</li><li>Acknowledgement ready for your bank</li></ul><a class="btn btn-ghost" href="{L('get-started')}">File free</a></div>
<div class="price featured"><span class="pill">Most NRIs choose this</span><h3>Form 146 · standard</h3><div class="amt">₹999 <small>per certificate, incl. GST</small></div><ul><li>Rent, NRO balance and FD interest, dividends, gifts</li><li>CA-signed Form 146 with UDIN</li><li>Form 145 filing, Form A2 and bank letter</li><li>DTAA rate applied where you qualify</li><li>Free corrections if the bank asks</li></ul><a class="btn btn-primary" href="{L('get-started')}">Get started</a></div>
<div class="price"><span class="pill">With tax computation</span><h3>Form 146 · property &amp; capital gains</h3><div class="amt">₹1,499 <small>per certificate, incl. GST</small></div><ul><li>Property sale, inheritance, shares, business payments</li><li>Capital gains or tax computation included</li><li>Everything in standard</li><li>Excess TDS flagged for refund</li></ul><a class="btn btn-ghost" href="{L('get-started')}">Get started</a></div>
<div class="price"><span class="pill">Through your bank</span><h3>Bank-referred customers</h3><div class="amt">₹499 <small>per certificate, incl. GST</small></div><ul><li>Standard package</li><li>When a partner bank refers you</li><li>Pack formatted to that bank's checklist</li></ul><a class="btn btn-ghost" href="{L('bank-partners')}">For banks</a></div>"""


# ======================= Round 2 additions =======================
NRIF_LOGO = """<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="20" fill="none" stroke="var(--brand)" stroke-width="2.5"/><path d="M4 22h36M22 2c6 6 6 34 0 40M22 2c-6 6-6 34 0 40" fill="none" stroke="var(--brand)" stroke-width="1.6"/><circle cx="22" cy="22" r="6" fill="var(--accent)"/></svg>"""


def logo_img(b, h=56, eager=False):
    src = b.asset("assets/nri-foundation-logo.png", "")
    src2 = b.asset("assets/nri-foundation-logo@2x.png", "")
    return f'<img class="nrif-logo" src="{src}" srcset="{src2} 2x" alt="{b.BRAND} logo" width="{int(h*320/215)}" height="{h}" loading="{'eager' if eager else 'lazy'}">'


def country_picker(L):
    opts = "".join(f'<option value="{L("send-money-from-india-to/" + c["slug"])}">{c["short"]}</option>' for c in COUNTRIES)
    return f"""<form class="country-picker" aria-label="Transfer funds out of India">
<label for="cp-country">Transfer funds out of India to</label>
<div class="picker-row"><select id="cp-country"><option value="">Select destination country</option>{opts}<option value="{L('send-money-abroad')}">Other countries</option></select>
<button class="btn btn-primary" type="submit">Start transfer →</button></div><div class="form-msg small" role="status"></div></form>"""


QUICK = [("Do I need Form 146?", "form-146-checker", "Free 30-second checker with your price"),
         ("Talk to a CA", "talk-to-ca", "Free 10-minute call with a Chartered Accountant"),
         ("Ask a question", "ask-a-question", "Get a written answer from our CA desk"),
         ("Sample certificate", "downloads#sample", "See what a Form 146 looks like"),
         ("Download RDF", "downloads#rdf", "Remittance Details Form to start your case"),
         ("Bank forms", "bank-forms", "Checklists and request forms for 12 banks"),
         ("Open NRE / NRO account", "open-nri-account", "Help choosing and opening the right account"),
         ("Best rate in your bank", "bank-rate-assistance", "Ask your own bank for its preferential rate")]


def quick_actions(L):
    return '<nav class="quick" aria-label="Quick actions">' + "".join(
        f'<a href="{L(s)}"><b>{n}</b><span>{d}</span></a>' for n, s, d in QUICK) + "</nav>"


def why_us(b, L):
    full = b.CLAIMS_MODE == "full"
    regs = " · ".join(f"{k.split(' (')[0]} {v}".strip() for k, v in b.REGISTRATIONS.items() if v) if full else ""
    items = [
        ("Largest* Form 145/146 (15CA/15CB) issuer in the world" if full else "Remittance certificates are all we do",
         "Thousands of NRIs and businesses trust us with their remittance paperwork." if full else "Specialists in Form 145/146, so your pack matches what banks ask for the first time."),
        ("Lowest fee in the world*" if full else "Among the lowest fees anywhere",
         f"Form 145 free, Form 146 from {b.PRICE_STD}. Our prices include GST. Online CA services we checked in November 2026 charge ₹2,999 to ₹5,000 + GST per remittance."),
        ("Government registered" if full else "Independent practising CAs",
         (("Registered with " + regs + ".") if regs else "Registered with the Income Tax Department, MCA, MSME (Udyam) and DGFT. Every Form 146 is signed by a practising CA with UDIN.") if full else "Every Form 146 is signed by a practising Chartered Accountant with a UDIN you can verify on the ICAI website."),
        ("Any bank, any amount", "From a ₹50,000 rent transfer to crores of sale proceeds, with every Indian bank."),
        ("100% remote documentation", "WhatsApp, email and video call. Door-step pick-up when a bank needs signed originals."),
        ("100% safe and secure", "We never ask for banking passwords or OTPs, and we never hold or move your money."),
        ("Certificate in 24 to 48 hours", "Once documents are complete. Simple cases are often done the same day."),
        ("Digital, with a real office", f"Online first, with offices in Bengaluru (Cunningham Road) and Kolkata that you can visit."),
    ]
    cards = "".join(f'<div class="why"><h3>{_h.escape(t)}</h3><p class="muted">{_h.escape(d)}</p></div>' for t, d in items)
    foot = f'<p class="muted small" style="margin-top:12px">{_h.escape(b.CLAIM_EVIDENCE)}</p>' if full and b.CLAIM_EVIDENCE else ""
    return f"""<section class="band"><div class="wrap">
<div class="why-head"><div><p class="eyebrow">Why us</p><h2>By NRIs, for NRIs</h2></div>
<a class="initiative" href="{L('about')}"><span>An initiative of</span>{logo_img(b)}</a></div>
<div class="why-grid">{cards}</div>{foot}</div></section>"""


def testimonials(b):
    if not b.TESTIMONIALS:
        return ""
    cards = "".join(f'<figure class="card"><blockquote>“{_h.escape(q)}”</blockquote><figcaption><b>{_h.escape(n)}</b><br><span class="muted small">{_h.escape(w)} · {_h.escape(t)}</span></figcaption></figure>' for q, n, w, t in b.TESTIMONIALS)
    return f'<section><div class="wrap"><p class="eyebrow">Clients</p><h2>What NRIs say</h2><div class="grid g3">{cards}</div></div></section>'


TIME_FIELDS = """<div><label for="{fid}-tz">Your time zone</label><select id="{fid}-tz" name="x_tz" data-label="Time zone"><option value="">Select</option><option>India (IST)</option><option>UK / Europe</option><option>US East</option><option>US West</option><option>Canada</option><option>Gulf (GST)</option><option>Singapore / HK</option><option>Australia / NZ</option></select></div>
<div><label for="{fid}-when">Best time to call</label><select id="{fid}-when" name="x_when" data-label="Best time"><option value="">Any time</option><option>Morning</option><option>Afternoon</option><option>Evening</option><option>Weekend</option></select></div>"""


def register_extra(b):
    page = b.page
    register_locations(b, page, lead_form, faq_block, cta_band, cert_mock)

    page(slug="talk-to-ca", title="Talk to a CA about Form 145/146: free 10-minute call",
         desc="Book a free 10-minute call with a Chartered Accountant about Form 145, Form 146 or repatriating money from India, at a time that suits your time zone.",
         h1="Talk to a CA", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid" style="align-items:start"><div>
<p class="eyebrow">Talk to a CA · Request a callback</p><h1>Speak to a Chartered Accountant, free</h1>
<p class="lead">A 10-minute call is usually enough to know which forms you need, what tax applies, and what it will cost. No obligation.</p>
<ul class="ticks"><li>Calls in your time zone, Monday to Saturday</li><li>Questions on Form 145/146, DTAA, capital gains, NRO limits</li><li>Or WhatsApp <a href="{b.wa_link('Hi, I want to talk to a CA about Form 145/146')}" target="_blank" rel="noopener">{b.PHONE}</a> right now</li></ul>
</div><div id="callback">{lead_form(L, heading="Request a callback", sub="Tell us when to call. A CA desk member calls you back.", purpose="Talk to a CA / callback", fid="cb", short=True, button="Request my callback", extra=TIME_FIELDS.replace("{fid}", "cb"))}</div></div></section>
<section><div class="wrap grid g3">
<div class="card"><h3>Before the call</h3><p class="muted">Keep your bank name, where the money came from and the rough amount handy.</p></div>
<div class="card"><h3>During the call</h3><p class="muted">We tell you the forms, documents, tax position and price for your case.</p></div>
<div class="card"><h3>After the call</h3><p class="muted">You get a written checklist on WhatsApp or email. Start whenever you are ready.</p></div>
</div></section>""", priority="0.8")

    page(slug="ask-a-question", title="Ask a question about Form 145/146 or NRI repatriation | " + b.SITE_NAME,
         desc="Ask our CA desk any question on Form 145, Form 146 (15CA/15CB), NRO repatriation, DTAA or bank remittance. Free written answer, usually the same day.",
         h1="Ask a question", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid" style="align-items:start"><div>
<p class="eyebrow">Ask a question</p><h1>Ask our CA desk anything</h1>
<p class="lead">Form 145, Form 146, DTAA, NRO limits, property sale tax, bank queries. You get a written answer, usually the same working day. Useful questions are added, without your name, to our <a href="{L('faq')}">FAQ</a>.</p>
</div>{lead_form(L, heading="Your question", sub="We reply on WhatsApp or email.", purpose="Question", fid="qa", button="Send my question")}</div></section>
<section class="band"><div class="wrap"><h2>Answered already</h2>{faq_block(FAQS[:8])}<p style="margin-top:14px"><a href="{L('faq')}">All questions →</a></p></div></section>""", priority="0.6")

    page(slug="downloads", title="Sample Form 146 certificate & Remittance Details Form download",
         desc="Download a sample Form 146 (15CB) CA certificate, the Remittance Details Form (RDF) to start your case, and bank remittance forms for 12 Indian banks.",
         h1="Downloads", body=lambda L: f"""
<section class="hero"><div class="wrap"><p class="eyebrow">Downloads</p><h1>Sample certificate, RDF and bank forms</h1><p class="lead prose">Everything you need to see what you will get and to start your case.</p></div></section>
<section><div class="wrap grid g3">
<div class="card" id="sample"><span class="pill">PDF · 1 page</span><h3 style="margin-top:10px">Sample Form 146 certificate</h3><p class="muted">An illustrative Form 146 (formerly 15CB) with example values, so you know what your bank will receive.</p><a class="btn btn-ghost" href="{b.asset('assets/downloads/sample-form-146-certificate.pdf', '')}" target="_blank" rel="noopener">Download sample (PDF)</a></div>
<div class="card" id="rdf"><span class="pill">PDF · 2 pages</span><h3 style="margin-top:10px">Remittance Details Form (RDF)</h3><p class="muted">Fill it in, sign it and send it to us on WhatsApp or email. It gives our CA everything needed to start.</p><a class="btn btn-primary" href="{b.asset('assets/downloads/remittance-details-form.pdf', '')}" target="_blank" rel="noopener">Download RDF (PDF)</a></div>
<div class="card"><span class="pill">12 banks</span><h3 style="margin-top:10px">Bank remittance forms</h3><p class="muted">Outward remittance request, Form A2 and NRO repatriation letters for Axis, HDFC, ICICI, SBI and more.</p><a class="btn btn-ghost" href="{L('bank-forms')}">Get bank forms</a></div>
</div></section>{cta_band(L)}""", priority="0.6")

    bank_opts = "".join(f"<option>{_h.escape(n)}</option>" for _, n in BANKS)
    bank_sel = '<div class="full"><label for="bf-bank">Which bank?</label><select id="bf-bank" name="bank" required><option value="">Select your bank</option>' + bank_opts + "</select></div>"
    page(slug="bank-forms", title="Bank remittance forms download: HDFC, ICICI, SBI, Axis",
         desc="Download outward remittance forms, Form A2 and NRO repatriation letters for 12 Indian banks, with the Form 145/146 checklist each bank asks for.",
         h1="Bank forms", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid" style="align-items:start"><div>
<p class="eyebrow">Download bank forms for remittance</p><h1>Remittance forms for your bank</h1>
<p class="lead">Every bank has its own outward remittance request, Form A2 format and NRO repatriation letter. Pick your bank and we send you the current set, with a checklist of what to attach.</p>
<div class="bank-chips">{''.join(f'<a href="{L("banks/" + s)}">{_h.escape(n)}</a>' for s, n in BANKS)}</div>
</div>{lead_form(L, heading="Get your bank's forms", sub="Instant download of your bank's checklist pack. We send the bank's own latest request forms on WhatsApp within one working hour.", purpose="Bank forms download", fid="bf", short=True, download=True, button="Get my bank's pack", extra=bank_sel)}</div></section>
<section><div class="wrap prose"><h2>Why we send them rather than link them</h2><p>Banks update their forms without notice and branch versions differ. Sending the current set with a checklist saves you a rejected submission.</p></div></section>""", priority="0.8")

    page(slug="open-nri-account", title="Open an NRE or NRO account: which one and how | " + b.SITE_NAME,
         desc="Need an NRE or NRO account to receive or repatriate money? We help you pick the right account and prepare documents for your bank's opening process.",
         h1="Open NRE / NRO account", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid" style="align-items:start"><div>
<p class="eyebrow">Open NRE / NRO account</p><h1>The right account before the money moves</h1>
<p class="lead">Rent and sale proceeds must land in an NRO account; foreign earnings belong in NRE. Getting this right first makes Form 145/146 and repatriation simple later.</p>
<ul class="ticks"><li>Which account you need: NRE, NRO or both</li><li>Document checklist for your bank's own opening process</li><li>Help converting an old resident savings account to NRO</li></ul>
<p class="muted small">Accounts are opened by the bank through its official process. We do not take deposits and are not paid by banks to recommend them.</p>
</div>{lead_form(L, heading="Get help opening an account", sub="Tell us where you live; we suggest the account type and send the checklist.", purpose="Open NRE / NRO account", fid="oa", short=True, button="Help me open an account")}</div></section>
<section><div class="wrap"><h2>NRE vs NRO at a glance</h2><div class="table-wrap"><table><thead><tr><th></th><th>NRE</th><th>NRO</th></tr></thead><tbody>
<tr><td>Use it for</td><td>Money earned abroad</td><td>Income in India: rent, pension, dividends, sale proceeds</td></tr>
<tr><td>Interest</td><td>Tax-free in India</td><td>Taxable, TDS applies</td></tr><tr><td>Sending money back abroad</td><td>Free</td><td>Up to USD 1 million a year with Form 145/146</td></tr></tbody></table></div>
<p style="margin-top:14px"><a href="{L('guides/nro-vs-nre-repatriation')}">Read the full NRO vs NRE guide →</a></p></div></section>""", priority="0.6")

    page(slug="bank-rate-assistance", title="Get your bank's preferential rate on a large remittance",
         desc="Sending a large amount abroad? We help you ask your own bank for its preferential (corporate) rate. No live rates; your bank sets the rate and sends the money.",
         h1="Best rate in your bank", body=lambda L: f"""
<section class="hero"><div class="wrap hero-grid" style="align-items:start"><div>
<p class="eyebrow">Book the best rate in your bank</p><h1>Ask your bank for its preferential rate</h1>
<p class="lead">On large transfers, many banks can offer better than their standard card rate if you ask the right desk before submitting. We help you prepare the request and the paperwork together.</p>
<ul class="ticks"><li>Who to ask in your bank and when</li><li>Your Form 145/146 pack ready so the rate request is not wasted</li><li>Your bank sets the rate and sends the money; we only help with the request</li></ul>
<div class="note">We do not quote, compare or sell exchange rates, and we never handle or convert your money. Any rate is offered by your own bank.</div>
</div>{lead_form(L, heading="Help me ask my bank", sub="Tell us your bank and rough amount.", purpose="Preferential rate at my bank", fid="br")}</div></section>""", priority="0.5")
