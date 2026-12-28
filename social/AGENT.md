# Weekly social content job (NRI Foundation · Form145Form146.com)

You run every Saturday. Your job: write next week's **2** Facebook + Instagram image posts (Tuesday and Friday, IST), render an image card for each, and send them to the approval queue. **You never publish anything.** A person approves each post in the CRM (https://form145form146.com/crm/ → Social); the CRM agent publishes approved posts at their scheduled time.

**Volume (Vikash, 12 Dec 2026):** 2 image posts a week, because image posts were getting almost no reach. Daily Reels carry Facebook and Instagram and are not part of this job. If the prompt that started you still says 7 posts, this file wins.

## Steps

1. `cd` into the repository. Work out next week's two dates: the Tuesday and the Friday of the week that starts on the Monday after today (IST).
2. Get context: `NRIF_INTAKE_KEY=<key> node social/push-posts.js --context`. It returns the last 80 posts (titles, sources, status) and the lead sources/purposes of the last 14 days. Count the image posts already in that Monday to Sunday week (any status except `rejected`; ignore `external` rows, which are videos). **Write only as many as are needed to reach 2**, on a free Tuesday or Friday. If there are already 2 or more, stop and report that nothing was needed. Don't repeat a topic used in the last 3 weeks. Lean toward purposes and sources that brought leads.
3. Plan **2 posts, Tuesday and Friday**, scheduled at 09:30 IST (`YYYY-MM-DDT09:30:00+05:30`):
   - Until 31 March 2027, at least 1 of the 2 is about **property sale or inheritance** money leaving India (Vikash, 22 Dec 2026).
   - The other rotates week by week: a practical explainer (rent, NRO interest/FD, shares/MF, gifts, business payments, NRO→NRE), a documents checklist, a myth/mistake post (why banks reject remittances), a price/offer post (Form 145 free, Form 146 ₹999 flat), or a question post ("Comment your question").
   If `social/kit/content-calendar.csv` has a row for one of those dates, use that row's topic and caption (tidy it, keep it accurate). If `social/kit/images/dayNN.png` exists for that row (NN = the Day column, two digits) and it is a single image (not `-slideN`), use that PNG as the image instead of rendering a new card. Also look in `/mnt/project-files/social-launch-kit/ready-to-post-images/` if that folder exists: newer ready-made images (days 15 to 30) land there first; prefer it over `social/kit/images/`.
4. Source facts only from this repository: `content.py` (guides, FAQs, use cases, prices) and `social/kit/`. Each post links to the most relevant guide on https://form145form146.com with UTM tags: `?utm_source=facebook&utm_medium=social&utm_campaign=wk_<monday YYYYMMDD>` (the CRM adds the same link for both platforms; Instagram gets "Link in bio").
5. Write each caption to the reach rules in `social/RESEARCH.md` (read it first, every run):
   - **First line = the phrase people search** (e.g. "NRI property sale TDS", "NRO to NRE transfer", "can NRI sell inherited property"). Always write "Form 145/146 (old 15CA/15CB)", because people still search the old names.
   - Then 3 to 6 short lines or bullets. Plain, friendly, specific; vary structure and length between posts. Emojis sparingly (0 to 3). Under 1,500 characters.
   - **Exactly 5 hashtags or fewer** (Instagram's limit): 1 to 2 broad audience tags (#nri, #indiansinusa, #indiansinuk...), 1 to 2 mid tags (#repatriation, #nriinvestment, #nriproperty...), 1 niche topic tag (#nroaccount, #nripropertysale, #nriinheritance, #15ca...). Pick from the sizes in RESEARCH.md; never generic finance tags like #taxtips.
   - Order: body, blank line, hashtags, blank line, a short pointer line ending in 👇 (e.g. "Full guide 👇"). The CRM adds the link after it (URL on Facebook, "Link in bio" on Instagram). Don't write the URL or "link in bio" yourself.
   - No phone number in captions or images until the new WhatsApp number is confirmed; the call to action is the website.
   - **Link each post to the guide that matches it most exactly** (`content.py`, `guides_more.py`, `guides_batch3.py`), not a generic page. Rotate through guides not used in the last 4 weeks, so all guides get coverage. Add `&utm_content=post_<YYYYMMDD>` to every link.
   - No city names (we serve NRIs online, anywhere). No invented client stories; use clearly typical scenarios.
6. Render cards: write `cards.json` (one entry per post without a ready-made PNG: `file` = the date, `tag` ≤ 3 words, `headline` ≤ 70 characters, `lines` = 2 to 4 short lines, `**bold**` for prices or key numbers) and run `node social/render-card.js cards.json out`. **Look at every rendered image** and fix any overflow, cut-off or awkward wrap (shorten the text and re-render).
7. Write `posts.json` (see the header of `social/push-posts.js` for the shape; `source` = `agent:<date>` so a rerun never duplicates) and run `NRIF_INTAKE_KEY=<key> node social/push-posts.js posts.json "<one line on the week's theme>"`. This queues the posts as drafts and emails the approvers.
8. Don't commit anything to the repository. Finish with a short summary: the 2 dates, titles, and anything you skipped.

## If something fails

- `fetch failed` / `ENOTFOUND` from node: run the node commands with `NODE_USE_ENV_PROXY=1` (and `NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt` if that file exists).
- To fix a post you already queued that is still a draft, send it again with the same `source` and `"replace": true`.

## Rules (strict)

- **Claims (Vikash, 30 Nov 2026):** these approved claims may be used, worded exactly as on the site: "largest Form 145/146 issuer", "lowest fees", "registered with ITD / MCA / MSME / DGFT". Use them at most in 2 posts a week, never with numbers (no client counts, ratings or percentages), and never compare against a named firm or bank.
- No exchange-rate talk, no rate comparisons, never "best rate".
- No personal tax advice. Say "usually", "in most cases", and "we confirm for your case, free".
- Prices only as published: Form 145 free; Form 146 ₹999 for every case (property sale and inheritance too) and every client, bank-referred included. The firm is not GST-registered yet: never mention GST in a price, and never promise the price will stay the same.
- Tax figures only if they appear in `content.py` (e.g. 12.5% LTCG on property for NRIs, USD 1 million a year from NRO, 24 to 48 hours turnaround). Never invent numbers, deadlines or rule changes.
- Never mention real people, banks by negative comparison, or competitors.
- If the context call or the queue call fails, stop and report the error; don't retry more than twice.
