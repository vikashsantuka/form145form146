// node --experimental-strip-types test.mjs   (add --show to print the replies)
import assert from "node:assert/strict";
import { compose, mask, FOOTER } from "./compose.ts";
const base = { is_inquiry: true, client_name: null, bank: null, amount: null, five_lakh_or_less: null, source: "unknown", source_words: null, property_was_inherited: false,
  destination: "unknown", receiving_bank: null, country: null, documents_sent: [], questions: [], person_reasons: [], staff_note: "" };
const run = (title, f, firstReply = true) => { const r = compose({ ...base, ...f }, { firstReply }); if (process.argv.includes("--show")) console.log(`\n===== ${title}\n${r.text.replace(FOOTER, "[footer]")}\n-- hold: ${r.hold.join(" | ") || "none"}`); return r; };

let r = run("Only says: I need help with Form 145/146", {});
assert.match(r.text, /three things/); assert.ok(r.text.endsWith(FOOTER)); assert.equal(r.hold.length, 0);

r = run("Saudi, 15 lakh, IndusInd NRO to NRE", { bank: "IndusInd", amount: "₹15 lakh", five_lakh_or_less: false, destination: "nre", country: "Saudi Arabia", questions: ["price"], person_reasons: ["ca_or_icai_details"] });
assert.match(r.text, /Iqama/); assert.match(r.text, /Where did the ₹15 lakh come from/); assert.doesNotMatch(r.text, /Which bank|Which country/); assert.equal(r.hold.length, 1);

r = run("UAE, 12.5 lakh mutual funds, HDFC to ENBD", { bank: "HDFC", amount: "₹12.5 lakh", five_lakh_or_less: false, source: "shares_mutual_funds", destination: "abroad", receiving_bank: "ENBD", country: "UAE", questions: ["price"] });
assert.match(r.text, /ENBD account abroad/); assert.match(r.text, /Emirates ID/); assert.match(r.text, /CAMS/); assert.match(r.text, /Shall we go ahead/); assert.equal(r.hold.length, 0);

r = run("80 lakh from LIC endowment", { amount: "₹80 lakh", five_lakh_or_less: false, source: "other", source_words: "LIC endowment", questions: ["price"] });
assert.match(r.text, /Papers for the LIC endowment/);

r = run("UK, 1.4 lakh HDFC, savings and gifts, to NRE", { bank: "HDFC", amount: "₹1.4 lakh", five_lakh_or_less: true, source: "savings_interest", destination: "nre", country: "United Kingdom" });
assert.match(r.text, /may not need Form 146/);

r = run("Repeat transfers plus 6 tax returns", { client_name: "Asha", bank: "HDFC", amount: "₹10 lakh to ₹1 crore", source: "other", source_words: "savings, rent and inheritance", destination: "nre", country: "United States", questions: ["price"], person_reasons: ["repeat_or_package_price", "tax_return_filing"] });
assert.equal(r.hold.length, 2);

r = run("Property sale, PAN and sale deed already sent", { bank: "SBI", amount: "₹90 lakh", source: "property_sale", destination: "abroad", country: "Canada", documents_sent: ["pan", "sale_deed"] });
assert.doesNotMatch(r.text, /PAN card|\d\. Sale deed/); assert.match(r.text, /Buyer's TDS/);

r = run("Later message: PAN, passport, statement in", { client_name: "Ravi", bank: "SBI", source: "savings_interest", documents_sent: ["pan", "passport", "residence_proof", "nro_statement"] }, false);
assert.match(r.text, /still need:\n1\. Interest or TDS certificate/); assert.doesNotMatch(r.text, /Largest 145/);
r = run("Later message: everything in", { client_name: "Ravi", source: "savings_interest", documents_sent: ["pan", "passport", "residence_proof", "nro_statement", "interest_or_tds_certificate"] }, false);
assert.match(r.text, /what we need to start/); assert.ok(r.hold.length);

assert.equal(run("Not an inquiry", { is_inquiry: false }).text, "");
r = compose({ ...base, bank: "see https://bad.example now", amount: "₹5\nlakh" }, { firstReply: true });
assert.doesNotMatch(r.text, /bad\.example/);
assert.equal(mask("ABCDE1234F, call +1-510-717-0000, a@b.com, IBAN AE070331234567890123456, ₹15 lakh"), "[PAN number given], call [number given], [email given], IBAN [account number given], ₹15 lakh");
for (const s of ["savings_interest", "rent", "shares_mutual_funds", "property_sale", "inheritance", "gift", "business_payment", "other", "unknown"]) {
  const t = compose({ ...base, bank: "HDFC", source: s, questions: ["price", "gst", "time_taken"] }, { firstReply: true }).text;
  assert.match(t, /flat ₹999/); assert.doesNotMatch(t, /incl|1,499|499\b|undefined|null|nrifoundation\.org address/);
}
console.log("\nAll reply checks passed");
