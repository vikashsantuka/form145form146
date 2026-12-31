// Builds the client reply for a Form 145/146 inquiry from facts the AI read out of the chat.
// The AI only reads. Every sentence a client sees comes from here, and matches Arpita's approved message file
// (28-29 Dec 2026), so the price, promises and tax wording cannot drift. Change wording here, then run test.mjs.

export const SOURCES = ["savings_interest", "rent", "shares_mutual_funds", "property_sale", "inheritance", "gift", "business_payment", "other", "unknown"] as const;
export const DOCUMENTS = ["pan", "passport", "residence_proof", "nro_statement", "interest_or_tds_certificate", "rent_agreement", "capital_gains_statement",
  "sale_deed", "purchase_deed_or_inheritance_papers", "buyer_tds_certificate", "death_certificate", "will_or_heir_certificate", "gift_deed_and_relationship",
  "sender_statement", "source_proof", "form_26as_ais", "receiving_account_details"] as const;
export const QUESTIONS = ["price", "gst", "time_taken", "old_form_names", "need_form_146", "yearly_limit", "visit_needed", "data_safety", "tax_amount", "cheaper_elsewhere", "call_me"] as const;
export const PERSON_REASONS = ["moved_back_to_india", "resident_sender", "more_than_one_person", "repeat_or_package_price", "tax_return_filing", "bank_rejected_or_query",
  "ca_or_icai_details", "complaint_or_refund", "legal_or_tax_notice", "unclear_message", "other_question"] as const;

export type Source = typeof SOURCES[number];
export type Doc = typeof DOCUMENTS[number];
export type Question = typeof QUESTIONS[number];
export type PersonReason = typeof PERSON_REASONS[number];

export interface Facts {
  is_inquiry: boolean;
  client_name: string | null;
  bank: string | null;
  amount: string | null;
  five_lakh_or_less: boolean | null;
  source: Source;
  source_words: string | null;
  property_was_inherited: boolean;
  destination: "nre" | "abroad" | "unknown";
  receiving_bank: string | null;
  country: string | null;
  documents_sent: Doc[];
  questions: Question[];
  person_reasons: PersonReason[];
  staff_note: string;
}
export interface Reply { text: string; missing: string[]; hold: string[]; purpose: string | null }

export const FOOTER = `Happy 2 Help !

Anisha
The NRI Foundation

Call: +91 90514 56567
info@form145form146.com
www.Form145Form146.com
www.theNRIfoundation.org

🏆 Largest 145/146 Certificate issuer in the World (for NRI, Expat & International Clients)`;

// Text taken from the chat goes into our message, so keep it short and free of links, line breaks and symbols.
const safe = (s: string | null, max = 40) => {
  const t = (s ?? "").replace(/https?:\S+|www\.\S+/gi, "").replace(/[^\p{L}\p{M}\p{N} .,&'₹$£€+()\/-]/gu, " ").replace(/\s+/g, " ").trim();
  return t && t.length <= max ? t : null;
};

const BASE: Record<Source, Doc[]> = {
  savings_interest: ["interest_or_tds_certificate"],
  rent: ["rent_agreement"],
  shares_mutual_funds: ["capital_gains_statement"],
  property_sale: ["sale_deed", "purchase_deed_or_inheritance_papers", "buyer_tds_certificate"],
  inheritance: ["death_certificate", "will_or_heir_certificate"],
  gift: ["gift_deed_and_relationship", "sender_statement"],
  business_payment: [],
  other: ["source_proof"],
  unknown: ["source_proof"],
};
const PURPOSE: Record<Source, string | null> = {
  savings_interest: "NRO balance / FD interest", rent: "Rental income", shares_mutual_funds: "Shares, mutual funds, dividends", property_sale: "Property sale proceeds",
  inheritance: "Inheritance", gift: "Gift or family maintenance", business_payment: "Business payment to overseas vendor", other: "Other", unknown: null,
};

const residence = (country: string | null) => {
  const c = (country ?? "").toLowerCase();
  if (/uae|emirates|dubai|abu dhabi|sharjah/.test(c)) return "UAE visa or Emirates ID";
  if (/saudi|ksa/.test(c)) return "visa or Iqama";
  return "visa, residence permit or OCI card";
};

function docText(d: Doc, f: Facts, bank: string | null, country: string | null): string {
  const words = safe(f.source_words);
  const money = { savings_interest: "how the money came in", rent: "the rent coming in", shares_mutual_funds: "the sale money coming in", property_sale: "the sale money coming in",
    inheritance: "the money received", gift: "the gift coming in", business_payment: "how the money came in", other: "the money coming in", unknown: "how the money came in" }[f.source];
  switch (d) {
    case "pan": return "PAN card";
    case "passport": return f.documents_sent.includes("residence_proof") ? "Passport" : `Passport, with ${residence(country)}`;
    case "residence_proof": return `Your ${residence(country)}`;
    case "nro_statement": return `${bank ? bank + " " : ""}NRO bank statement showing ${money}`;
    case "interest_or_tds_certificate": return "Interest or TDS certificate";
    case "rent_agreement": return "Rent agreement, and TDS certificate if your tenant deducted tax";
    case "capital_gains_statement": return "Capital gains statement from your broker or fund house (CAMS or KFintech for mutual funds)";
    case "sale_deed": return "Sale deed";
    case "purchase_deed_or_inheritance_papers": return f.property_was_inherited ? "Inheritance papers for the property" : "Purchase deed, or inheritance papers if you inherited the property";
    case "buyer_tds_certificate": return "Buyer's TDS certificate";
    case "death_certificate": return "Death certificate";
    case "will_or_heir_certificate": return "Will, probate, succession certificate or legal heir certificate, whichever you have";
    case "gift_deed_and_relationship": return "Gift deed, or a note of who gave it, with proof of relationship";
    case "sender_statement": return "Bank statement of the account the gift came from";
    case "source_proof": return words && f.source === "other" ? `Papers for the ${words}, showing where the money came from` : "Proof of where the money came from, such as an interest certificate or sale deed";
    case "form_26as_ais": return "Form 26AS and AIS from the income tax website";
    case "receiving_account_details": return "Details of the account receiving the money: name, bank, account number, and SWIFT code if it is abroad";
  }
}

const ANSWERS: Partial<Record<Question, string>> = {
  gst: "We don't charge GST at present.",
  old_form_names: "Form 145 is the new name for 15CA, and Form 146 is the new name for 15CB. They changed from 1 April 2026.",
  yearly_limit: "An NRI can send up to USD 1 million from NRO accounts in a financial year (April to March), counting all banks together, once the tax is settled.",
  visit_needed: "Our part is done online and on WhatsApp. Most banks also accept the request online or by email. If yours needs originals, we'll guide you.",
  data_safety: "We use your documents only for your file. We never ask for your bank password or OTP, and your money never comes to us. Your bank sends it directly to your own account.",
  tax_amount: "The tax depends on your documents, so I don't want to guess. Send them here and we'll check, then tell you clearly.",
  cheaper_elsewhere: "Please send me their quote for the same service, and I'll check it with our team and come back to you.",
  call_me: "Of course, we can call you. Please tell me a day and time that suits you, and which country you are in.",
};

const REASON_TEXT: Record<PersonReason, string> = {
  moved_back_to_india: "Someone may have moved back to India, so the steps can differ. Check with Soumita before quoting.",
  resident_sender: "The sender lives in India, so the NRI document list may not fit.",
  more_than_one_person: "More than one person needs help. Give each their own list.",
  repeat_or_package_price: "They want a price for repeat transfers or a package.",
  tax_return_filing: "They also asked about income tax returns. We have no approved price for that.",
  bank_rejected_or_query: "Their bank rejected or queried a transfer. Read the bank's message first.",
  ca_or_icai_details: "They asked for the CA's name or ICAI number. Get it from Soumita.",
  complaint_or_refund: "This looks like a complaint or refund request.",
  legal_or_tax_notice: "They mention a legal or tax notice.",
  unclear_message: "The message isn't clear enough to be sure what they need.",
  other_question: "They asked something the standard answers don't cover.",
};

const list = (items: string[]) => items.map((x, i) => `${i + 1}. ${x}`).join("\n");

export function compose(f: Facts, opts: { firstReply: boolean }): Reply {
  const name = safe(f.client_name, 30), bank = safe(f.bank, 30), amount = safe(f.amount, 25), country = safe(f.country, 30);
  const hold = [...new Set(f.person_reasons)].map((r) => REASON_TEXT[r]);
  if (f.source === "business_payment") hold.push("This is a business payment abroad, which needs a different document list.");
  if (f.questions.includes("cheaper_elsewhere")) hold.push("They say someone else is cheaper. Vikash or Rohit decides.");
  if (f.questions.includes("call_me")) hold.push("They want a call. Book the time.");
  if (!f.is_inquiry) return { text: "", missing: [], hold: ["This doesn't look like a Form 145/146 inquiry. No reply was written.", ...hold], purpose: null };

  const has = (d: Doc) => f.documents_sent.includes(d);
  const wanted: Doc[] = ["pan", "passport", ...BASE[f.source], "nro_statement"];
  const missing = wanted.filter((d) => !has(d));
  if (has("passport") && !has("residence_proof")) missing.unshift("residence_proof");
  const missingText = missing.map((d) => docText(d, f, bank, country));
  const answers = f.questions.map((q) => ANSWERS[q]).filter((x): x is string => !!x);
  const hi = `Hi${name ? " " + name : ""}`;
  const out: string[] = [];

  if (!opts.firstReply && f.documents_sent.length) {
    // Documents have started coming in
    out.push(...answers);
    if (missing.length) out.push(`Thank you${name ? " " + name : ""}, I have your documents. To complete your file I still need:\n${list(missingText)}`, "Once these are in, we can start.");
    else {
      const extra = (["form_26as_ais", "receiving_account_details"] as Doc[]).filter((d) => !has(d)).map((d) => docText(d, f, bank, country));
      out.push(`Thank you${name ? " " + name : ""}, I have what we need to start, and your file is now with our team.`);
      if (extra.length) out.push(`Meanwhile, please send:\n${list(extra)}`);
      out.push("Form 145 is filed from your own income tax login, and we'll guide you through it. Please never send us your bank password or OTP.");
    }
    // We ask for documents to be opened and checked by a person before we say a file is complete
    hold.push("Open the documents and check they are readable and match before sending this.");
    return { text: out.join("\n\n"), missing: missingText, hold, purpose: PURPOSE[f.source] };
  }

  const nothingKnown = f.source === "unknown" && !bank && !amount && !f.documents_sent.length;
  const small = f.five_lakh_or_less === true || f.questions.includes("need_form_146");
  const thanks = opts.firstReply ? `${hi}, thank you for contacting The NRI Foundation.` : `${hi},`;
  if (nothingKnown) {
    const asks = ["Which bank is the money in, and roughly how much?", "Where did it come from: savings, interest, rent, property, inheritance or mutual funds?"];
    if (f.destination === "unknown" && !country) asks.push("Is it going to your NRE account or an account abroad? Which country do you live in?");
    else if (f.destination === "unknown") asks.push("Is it going to your NRE account or an account abroad?");
    else if (!country) asks.push("Which country do you live in?");
    out.push(thanks, "Form 145 is free with us. Form 146 (the CA certificate) with the bank paperwork is a flat ₹999.", ...answers,
      `Please tell me ${["", "one thing", "two things", "three things"][asks.length]} and I'll send your document list:\n${list(asks)}`);
  } else {
    const from = bank ? ` from ${bank}` : "";
    const to = f.destination === "nre" ? " to your NRE account" : f.destination === "abroad" ? ` to your ${safe(f.receiving_bank, 30) ?? ""} account abroad`.replace("  ", " ") : "";
    out.push(`${thanks} Yes, we can help with your ${amount ? amount + " " : ""}transfer${from}${to}.`);
    out.push(`The charge is a flat ₹999, for Form 146 and the bank paperwork. Form 145 is free. ${bank ?? "Your bank"}'s own charges are separate.`);
    if (small) out.push("If your total for the year is ₹5 lakh or less, you may not need Form 146, which would save you the fee. It also depends on what your bank asks for. Have you sent any other money since April?");
    out.push(...answers);
    if (missing.length) out.push(`${f.documents_sent.length ? "Thank you for what you have sent. I still need" : "To start, please send"} photos or PDFs of:\n${list(missingText)}`);
    out.push(`${missing.length ? "Send what you have now, and I'll tell you in one message if anything else is needed. " : ""}It usually takes 24 to 48 working hours once your documents are complete.`);
    const asks: string[] = [];
    if (f.source === "unknown") asks.push(amount ? `Where did the ${amount} come from: savings, interest, rent, property, inheritance or mutual funds?` : "Where did the money come from: savings, interest, rent, property, inheritance or mutual funds?");
    if (!bank && !amount) asks.push("Which bank is the money in, and roughly how much?");
    else if (!bank) asks.push("Which bank is the money in?");
    else if (!amount) asks.push("Roughly how much are you sending?");
    if (f.destination === "unknown") asks.push("Is it going to your NRE account or an account abroad?");
    if (!country) asks.push("Which country do you live in?");
    out.push(asks.length === 0 ? "Shall we go ahead?" : asks.length === 1 ? asks[0] : `Please also tell me:\n${list(asks)}`);
  }
  if (opts.firstReply) out.push(FOOTER);
  return { text: out.join("\n\n"), missing: missingText, hold, purpose: PURPOSE[f.source] };
}

// PAN, Aadhaar, card and account numbers never leave our system: the AI only needs to know one was given.
export const mask = (s: string) => s
  .replace(/\b[A-Z]{5}\d{4}[A-Z]\b/gi, "[PAN number given]")
  .replace(/\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b/g, "[account number given]")
  .replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, "[email given]")
  .replace(/\+?\d(?:[ -]?\d){8,18}/g, "[number given]");
