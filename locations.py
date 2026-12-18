"""Country and city landing pages added 1 Dec 2026 (SEO batch 3).

EXTRA_COUNTRIES extends content.COUNTRIES (same fields, same page template: /send-money-from-india-to/<slug>/).
CITIES get their own template: /form-145-146-in/<slug>/ plus a hub at /form-145-146-in/.
Cities with an office (Kolkata, Bengaluru) show the address and carry LocalBusiness-style schema for Google.
"""
import html as _h

EXTRA_COUNTRIES = [
    dict(slug="saudi-arabia", name="Saudi Arabia", short="Saudi Arabia", cur="SAR", tax="Saudi", note="Saudi Arabia does not tax most individual salaries, so Indian TDS is often the only tax on your Indian income. A Saudi tax residency certificate can bring the lower India–Saudi Arabia treaty rate on interest and dividends."),
    dict(slug="qatar", name="Qatar", short="Qatar", cur="QAR", tax="Qatari", note="Qatar has no personal income tax on salaries, so getting Indian TDS right first time matters. A Qatar tax residency certificate can lower Indian tax on NRO interest under the India–Qatar treaty."),
    dict(slug="kuwait", name="Kuwait", short="Kuwait", cur="KWD", tax="Kuwaiti", note="Kuwait does not levy personal income tax, so the Indian tax shown on Form 146 is usually the final tax on that income. A Kuwaiti residency certificate can bring treaty rates on some income."),
    dict(slug="oman", name="Oman", short="Oman", cur="OMR", tax="Omani", note="Oman does not currently tax most individual employment income. If you have a tax residency certificate from Oman, the India–Oman treaty can lower Indian tax on interest and dividends."),
    dict(slug="hong-kong", name="Hong Kong", short="Hong Kong", cur="HKD", tax="Hong Kong", note="Hong Kong taxes on a territorial basis, so Indian income is usually not taxed there. India and Hong Kong have a tax treaty in force, which can reduce Indian tax on interest with a Hong Kong residency certificate."),
    dict(slug="netherlands", name="the Netherlands", short="Netherlands", cur="EUR", tax="Dutch", note="Dutch residents are taxed on worldwide assets and income under the box system; keep Form 146 and TDS proof so your adviser can claim relief for Indian tax under the India–Netherlands treaty."),
    dict(slug="france", name="France", short="France", cur="EUR", tax="French", note="French tax residents declare foreign income and accounts each year; the Indian TDS on your Form 146 supports a credit under the India–France treaty."),
    dict(slug="ireland", name="Ireland", short="Ireland", cur="EUR", tax="Irish", note="Irish residents are generally taxed on worldwide income and can claim credit for Indian tax under the India–Ireland treaty; your Form 146 and TDS certificates are the evidence."),
    dict(slug="switzerland", name="Switzerland", short="Switzerland", cur="CHF", tax="Swiss", note="Swiss residents declare foreign income and assets in their cantonal return; the India–Switzerland treaty can lower Indian tax on interest and dividends with a Swiss residency certificate."),
    dict(slug="japan", name="Japan", short="Japan", cur="JPY", tax="Japanese", note="Japan taxes permanent residents on worldwide income, with credit for foreign tax paid; Form 146 records the Indian tax for your Japanese return."),
    dict(slug="malaysia", name="Malaysia", short="Malaysia", cur="MYR", tax="Malaysian", note="Malaysia's rules on foreign-sourced income for individuals have changed in recent years; keep your Form 146 and Indian TDS proof in case your adviser needs to claim treaty relief."),
    dict(slug="south-africa", name="South Africa", short="South Africa", cur="ZAR", tax="South African", note="South African residents are taxed on worldwide income and can usually claim a credit for Indian tax under the India–South Africa treaty; Form 146 shows what India deducted."),
    dict(slug="italy", name="Italy", short="Italy", cur="EUR", tax="Italian", note="Italian residents report foreign income and assets, and can generally claim credit for Indian tax under the India–Italy treaty; keep Form 146 and the bank advice."),
    dict(slug="sweden", name="Sweden", short="Sweden", cur="SEK", tax="Swedish", note="Swedish residents are taxed on worldwide income with credit for foreign tax under the India–Sweden treaty; your Form 146 and TDS certificates support the claim."),
    dict(slug="kenya", name="Kenya", short="Kenya", cur="KES", tax="Kenyan", note="Kenyan residents can usually claim relief for Indian tax under the India–Kenya treaty; keep Form 146 and TDS certificates for your KRA filing."),
]

OFFICES = {
    "kolkata": dict(label="Registered office", street="Room No. 118, 6th Floor, Stephen House, 56E, Hemanta Basu Sarani, BBD Bag", locality="Kolkata", region="West Bengal", postal="700001",
                    maps="https://www.google.com/maps/search/?api=1&query=Stephen+House+56E+Hemanta+Basu+Sarani+Kolkata+700001"),
    "bengaluru": dict(label="Corporate office", street="Cunningham Road", locality="Bengaluru", region="Karnataka", postal="560052",
                      maps="https://www.google.com/maps/search/?api=1&query=Cunningham+Road+Bengaluru+560052"),
}

CITIES = [
    dict(slug="kolkata", name="Kolkata", state="West Bengal",
         local="Our registered office is in Kolkata, in the BBD Bagh business district. Many of our clients are NRIs whose families still live in Kolkata, Howrah and Salt Lake, selling an old family flat or ancestral house, or clearing a parent's bank accounts after an inheritance.",
         cases=["Sale of ancestral homes and flats in south Kolkata, Salt Lake and Howrah", "Inheritance and succession certificates through Kolkata courts", "Rent from flats let to companies and families", "Old NRO fixed deposits with public sector banks"],
         diaspora="the USA, the UK, Canada, Australia and the Gulf"),
    dict(slug="bengaluru", name="Bengaluru", state="Karnataka",
         local="Our corporate office is on Cunningham Road in central Bengaluru. Bengaluru's NRIs are often tech professionals in the US, the UK and Singapore with an apartment let out in Whitefield, Sarjapur or Electronic City, or ESOP and mutual fund money they want to take abroad.",
         cases=["Sale or rent of apartments in Whitefield, Sarjapur Road, Hebbal and Electronic City", "Shares, ESOPs and mutual fund redemptions", "EPF withdrawals after moving abroad", "Payments by Bengaluru startups to foreign vendors and SaaS providers"],
         diaspora="the USA, the UK, Singapore, Germany and Canada"),
    dict(slug="mumbai", name="Mumbai", state="Maharashtra",
         local="Mumbai and Thane property is high-value, so TDS on a sale is large and planning a lower TDS certificate before the deal often saves lakhs. Cooperative housing society transfers and old tenancy flats need extra paperwork.",
         cases=["Sale of flats in Mumbai, Navi Mumbai and Thane", "Redevelopment compensation and new flats from society redevelopment", "Shares and mutual funds held with Mumbai brokers", "Business payments by Mumbai companies to overseas parties"],
         diaspora="the UAE, the UK, the USA and Singapore"),
    dict(slug="delhi-ncr", name="Delhi NCR", state="Delhi, Haryana and Uttar Pradesh",
         local="Delhi NCR NRIs often own builder floors in Delhi or apartments in Gurugram and Noida. Leasehold to freehold conversion, GPA sales from the past and stamp duty differences across Delhi, Haryana and UP make documents the main challenge.",
         cases=["Sale of builder floors in Delhi and apartments in Gurugram and Noida", "Rent from flats and commercial space", "Inherited property with older GPA or leasehold papers", "Gifts from parents to children abroad"],
         diaspora="the USA, Canada, the UK and Australia"),
    dict(slug="chennai", name="Chennai", state="Tamil Nadu",
         local="Chennai NRIs are concentrated in the US, Singapore and the Gulf. Many hold family property in Chennai and nearby towns, plus long-running NRO fixed deposits with high TDS that can often be reduced under a treaty.",
         cases=["Sale of family houses and apartments in Chennai", "NRO fixed deposits and interest TDS refunds", "Inheritance of property and deposits", "Pension of retired parents moving abroad"],
         diaspora="the USA, Singapore, Malaysia and the Gulf"),
    dict(slug="hyderabad", name="Hyderabad", state="Telangana",
         local="Hyderabad has one of the largest US-bound NRI communities, especially from the IT sector. Apartments in Gachibowli, Kondapur and Kokapet, and plots in the outskirts, are common sales. Some plots are agricultural land, which has its own rules.",
         cases=["Sale of apartments and open plots around Hyderabad", "Agricultural land in Telangana and Andhra Pradesh", "Rent from apartments let to IT employees", "Mutual funds and ESOPs"],
         diaspora="the USA, the UK, Australia and the Gulf"),
    dict(slug="pune", name="Pune", state="Maharashtra",
         local="Pune NRIs often bought an apartment early in their career in Hinjewadi, Kharadi or Baner and now want to sell or let it from abroad. A power of attorney signed abroad is common here.",
         cases=["Sale of apartments in Hinjewadi, Kharadi, Baner and Wakad", "Rent and rental TDS from IT-sector tenants", "Power of attorney sales from abroad", "EPF and PPF withdrawals"],
         diaspora="the USA, Germany, the UK and Canada"),
    dict(slug="ahmedabad", name="Ahmedabad", state="Gujarat",
         local="Gujarati families have large communities in the US, the UK, Canada and East Africa. Ahmedabad and Vadodara clients often have inherited property, joint family holdings and business-linked payments.",
         cases=["Sale of inherited houses and plots in Ahmedabad, Vadodara and Surat", "Gifts and family maintenance to relatives abroad", "Agricultural land inherited in Gujarat", "Payments by family businesses to overseas suppliers"],
         diaspora="the USA, the UK, Canada and Kenya"),
    dict(slug="kochi", name="Kochi and Kerala", state="Kerala",
         local="Kerala has one of the largest Gulf diasporas. Clients from Kochi, Thrissur, Kottayam and Thiruvananthapuram often send savings home to NRE accounts, then later want to move NRO money, rent or property proceeds back to the Gulf, Europe or the US.",
         cases=["Sale of houses and land in Kerala", "NRO deposits and rent from Gulf NRIs", "Inheritance of family property", "Moving money to children studying or working in Europe and Canada"],
         diaspora="the UAE, Saudi Arabia, Qatar, Kuwait, Oman and the UK"),
    dict(slug="chandigarh-punjab", name="Chandigarh and Punjab", state="Punjab, Haryana and Chandigarh",
         local="Punjab's NRIs are concentrated in Canada, the UK, Australia and the US. Many own agricultural land and houses in Punjab and want to sell after parents pass away. Agricultural land can only be sold to resident Indian citizens, and rural land is usually not taxed as a capital gain.",
         cases=["Sale of agricultural land and village houses in Punjab", "Houses in Chandigarh, Mohali, Ludhiana and Jalandhar", "Inheritance and mutation of land records", "Pension and family maintenance"],
         diaspora="Canada, the UK, Australia and the USA"),
]


def register_locations(b, page, lead_form, faq_block, cta_band, cert_mock):

    def hub(L):
        cards = "".join(
            f'<a class="card" href="{L("form-145-146-in/" + c["slug"])}"><h3>{_h.escape(c["name"])}{" · office" if c["slug"] in OFFICES else ""}</h3><p class="muted">{_h.escape(c["local"][:130].rsplit(" ", 1)[0])}…</p><span class="more">See local help →</span></a>'
            for c in CITIES)
        return f"""
<section class="hero"><div class="wrap"><p class="eyebrow">Near you</p><h1>Form 145 and Form 146 help, city by city</h1>
<p class="lead prose">We work fully online for NRIs everywhere, with offices in Kolkata and Bengaluru. Pick the city where your property, bank account or family is.</p></div></section>
<section><div class="wrap grid g3">{cards}</div></section>{cta_band(L)}"""
    page(slug="form-145-146-in", title="Form 145/146 (15CA/15CB) CA near you: Indian cities | " + b.SITE_NAME,
         desc="Form 145 and Form 146 (formerly 15CA/15CB) help for NRIs with property or accounts in Kolkata, Bengaluru, Mumbai, Delhi NCR, Chennai, Hyderabad, Pune, Ahmedabad, Kerala and Punjab.",
         h1="Cities", body=hub, priority="0.7")

    for c in CITIES:
        off = OFFICES.get(c["slug"])
        cfaq = [
            (f"Do I need to visit your office in {c['name']}?", ("No. Everything can be done online by WhatsApp, email and video call. You are welcome to visit our " + off["label"].lower() + " at " + off["street"] + ", " + off["locality"] + " " + off["postal"] + " by appointment.") if off else f"No. We handle {c['name']} cases fully online by WhatsApp, email and video call, wherever you live."),
            (f"Can you work with my bank branch in {c['name']}?", "Yes. We prepare Form 145, Form 146, Form A2 and the bank's own request letter to match your branch's checklist. Most branches accept them by email from your registered address or through internet banking."),
            ("What does it cost?", f"Form 145 is free. Form 146 with bank paperwork is {b.PRICE_STD} incl. GST, or {b.PRICE_COMPLEX} incl. GST for property, inheritance and capital gains cases."),
        ]
        cases = "".join(f"<li>{_h.escape(x)}</li>" for x in c["cases"])
        sch = [b.faq_schema(cfaq), b.service_schema(f"Form 145 and Form 146 for NRIs in {c['name']}", c["local"], 999, "form-145-146-in/" + c["slug"])]
        if off:
            sch.append({"@context": "https://schema.org", "@type": "AccountingService", "@id": b.DOMAIN + "/form-145-146-in/" + c["slug"] + "/#office",
                        "name": f"{b.BRAND} ({off['locality']})", "parentOrganization": {"@id": b.DOMAIN + "/#org"},
                        "url": b.abs_url("form-145-146-in/" + c["slug"]), "telephone": b.PHONE_TEL, "email": b.EMAIL,
                        "image": b.DOMAIN + "/assets/nri-foundation-logo@2x.png", "priceRange": "₹0 – ₹1,499",
                        "address": {"@type": "PostalAddress", "streetAddress": off["street"], "addressLocality": off["locality"],
                                    "addressRegion": off["region"], "postalCode": off["postal"], "addressCountry": "IN"},
                        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "21:00"}],
                        "areaServed": [c["name"], "Worldwide"], "hasMap": off["maps"]})

        def body(L, c=c, off=off, cfaq=cfaq, cases=cases):
            office = (f"""<div class="card" style="margin:20px 0"><h3>Our {off['label'].lower()} in {off['locality']}</h3>
<p>{b.BRAND}<br>{_h.escape(off['street'])}<br>{off['locality']}, {off['region']} {off['postal']}<br>India</p>
<p>Call or WhatsApp <a href="tel:{b.PHONE_TEL}">{b.PHONE}</a> · <a href="mailto:{b.EMAIL}">{b.EMAIL}</a><br>Monday to Saturday, 9 am to 9 pm IST. Visits by appointment.</p>
<p><a href="{off['maps']}" target="_blank" rel="noopener">Open in Google Maps →</a></p></div>""" if off else "")
            others = " · ".join(f'<a href="{L("form-145-146-in/" + o["slug"])}">{_h.escape(o["name"])}</a>' for o in CITIES if o["slug"] != c["slug"])
            return f"""
<section class="hero"><div class="wrap hero-grid"><div><p class="eyebrow">{_h.escape(c['name'])}, {_h.escape(c['state'])}</p>
<h1>Form 145 and Form 146 (15CA/15CB) for NRIs in {_h.escape(c['name'])}</h1>
<p class="lead">Property, rent, deposits or an inheritance in {_h.escape(c['name'])}? We prepare the CA certificate, file the declaration and fill your bank's forms so your money reaches your account abroad. Form 145 free, Form 146 from {b.PRICE_STD} incl. GST.</p>
<div class="btn-row"><a class="btn btn-primary" href="#lead-city">Get a free check</a></div></div>{cert_mock()}</div></section>
<section><div class="wrap article-grid"><div class="prose">
<h2>NRIs and {_h.escape(c['name'])}</h2><p>{_h.escape(c['local'])}</p>
{office}
<h2>What we help with in {_h.escape(c['name'])}</h2><ul class="ticks">{cases}</ul>
<p>Most of our {_h.escape(c['name'])} clients live in {_h.escape(c['diaspora'])}. See country pages under <a href="{L('send-money-abroad')}">send money abroad</a>.</p>
<h2>How it works</h2>
<ol><li>Tell us the purpose and amount. We send back the exact document list for your case and your bank, free.</li><li>A practising CA prepares Form 146 with UDIN, usually within 24 to 48 hours.</li><li>We file Form 145 with you and fill Form A2 and the bank's request.</li><li>Your bank sends the money to your overseas account.</li></ol>
<h2>Useful guides</h2><ul>
<li><a href="{L('guides/nri-capital-gains-tax-property')}">Capital gains tax when an NRI sells property</a></li>
<li><a href="{L('guides/nri-power-of-attorney-property-sale')}">Selling from abroad with a power of attorney</a></li>
<li><a href="{L('guides/sell-inherited-property-nri')}">Selling inherited property</a></li>
<li><a href="{L('guides/documents-required-form-145-146')}">Documents checklist</a></li></ul>
<h2>Questions</h2>{faq_block(cfaq)}
<p class="small">Other cities: {others}</p>
</div><aside class="sticky-side" id="lead-city">{lead_form(L, fid='cy')}</aside></div></section>{cta_band(L)}"""
        page(slug="form-145-146-in/" + c["slug"], title=f"Form 145/146 (15CA/15CB) CA for NRIs in {c['name']} | {b.BRAND}",
             desc=f"Form 145 and Form 146 (formerly 15CA/15CB) for NRIs with property, rent, deposits or inheritance in {c['name']}. Form 145 free, Form 146 from ₹999 incl. GST, bank forms included.",
             h1=f"Form 145 and Form 146 in {c['name']}", crumb=c["name"], crumbs=[("Cities", "form-145-146-in")], body=body, schema=sch, priority="0.7")
