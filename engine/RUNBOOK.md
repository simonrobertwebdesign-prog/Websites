# Runbook for automated runs

History: batch 1 (10 previews) was approved by Simon and sent on 18 Nov 2026. 29 Nov 2026: Netlify's free monthly credits ran out (20 production deploys), so new previews moved to the free `previews` branch (see Hosting). **29 Dec 2026: full review after ~120 emails got 1 reply (Simon: "change, compare and remake till it gets results"). The outreach was rebuilt; read "Lessons from the 29 Dec review" at the end before anything else.**

Every scheduled run starts fresh. Read this whole file first and follow it exactly.

## The business

- Simon Robert Web Design. Simon is a college student in Oxfordshire. He reviews work; Claude does the rest.
- Offer (never change it without Simon): **Standard £400 / Premium £900**, one-off. 2 rounds of changes. Live within 7 days of the go-ahead. Client buys their own web address (~£10/yr). 50% upfront, 50% before go-live. Optional £30/month care plan.
- Gmail: simonrobert.webdesign@gmail.com (Gmail connector).
- Repo: `simonrobertwebdesign-prog/websites` (attach with add_repo, access "push"). Commit as `Simon Robert Web Design <simonrobert.webdesign@gmail.com>`.
- Hosting: Netlify project `simonrobert-webdesign`, site id `e785ab4c-4176-49b8-b92b-d6099339a016`. Netlify builds from GitHub by itself on every push (don't run any deploy command).
  - **Free plan: 300 credits a month (period starts on the 18th). Every push to `main` is a production deploy and costs 15 credits, so at most 20 a month. When credits run out, production deploys are skipped until the 18th. Branch deploys are free.**
  - So since 29 Nov 2026 (Simon chose this) **new previews go on the `previews` branch**, which Netlify publishes free at **https://previews--simonrobert-webdesign.netlify.app**. The main site (https://simonrobert-webdesign.netlify.app, branch `main`) holds the homepage, privacy page and the previews emailed before 29 Nov, which keep their old links.
- Git: after cloning, work on the `previews` branch: `git checkout -B previews origin/previews`. `main` must always stay an ancestor of `previews` (never commit to `main` directly).
  - New previews: push `previews` only (free): `git -c push.negotiate=true push origin HEAD:previews`
  - Removing a preview (stop / not interested / 90-day clean-up) or changing the main site: push both in one command (15 credits): `git -c push.negotiate=true push origin HEAD:previews HEAD:main`. If production deploys are paused (Netlify Deploys page says "Skipped due to account credit usage exceeded"), tell Simon the old main-address copy comes down on the 18th.
- Tracker: Sheets artifact `cc2b043c-fd2c-4b11-891a-160bec533506` (node `f0971686-24a8`, engine `workbook`). Tabs: **Email leads**, **Do not contact**, **Scripts**, Leads (old, ignore).

## Hard rules (never break these)

1. **Simon approves every email in the chat first.** Create each email as a Gmail draft, then show Simon in the chat (SendUserMessage) who it goes to, why, the preview link and the email text, and ask for his go-ahead. Send only after he says go (or names which ones), and send by draft id (`send_message` with `draftId`) so nothing can ever go twice. If he asks for a change, update the draft and ask again. If he doesn't answer, send nothing.
   **Exception** (Simon, 7 Dec 2026: "go, yes, yes"): the standard follow-up in Run A step 4 goes out without asking him. Since 29 Dec, his **go** to a batch also covers that batch's follow-up 2 (the go-ahead message shows both follow-ups). First emails, replies to leads and anything else still wait for his go. A go to first emails never means "send now": they wait for the next weekday morning run (hard rule 15). A go to a reply to someone who wrote back does mean now: send it straight away.
2. **Only limited companies.** Check each one is **Active** on Companies House (find-and-update.company-information.service.gov.uk) and record the company number. Never email sole traders or partnerships.
3. **Check the Do not contact tab and Gmail (search the address) before drafting.** Never contact anyone twice unless they replied.
4. The email address must be one the business publishes itself (its website, Which? Trusted Traders, etc.).
5. **Reviews:** only real 5-star reviews, word for word. Trim with "…" and never change words. Label them with where they came from (e.g. "Which? review"). Never invent a reviewer name.
6. **No invented facts.** Years trading, accreditations, insurance, areas, "free quotes" etc. must come from the business's own published info. If unsure, leave it out. Set `"free_quotes": true` only if the business says it offers free quotes.
7. The "what's wrong with your current site" line in each email must be something you saw on their site **today**. "No website" only if a web search finds none.
8. Photos: Unsplash only, `plus: "none"`, call `download_asset` for every photo used, and credit photographers in `credits`. Emails say the photos are stock.
9. **At most 10 new leads per day.**
10. Run `python3 engine/check.py --prune` before every push. **Never push if it fails.** One push per run.
11. Anything outside the standard offer (discounts, extra pages, deadlines, payments, logins, legal questions): don't agree. Draft a holding reply and tell Simon.
    **Price complaints** (agreed with Simon 18 Nov 2026), in this order and one step per reply: (1) don't cut the price, remind them what they get (already built, live in 7 days, 2 rounds of changes, they own it); (2) offer Standard £400 instead of Premium; (3) point out they only pay half (£200) to start; (4) last resort only: Standard for £300 if paid in full upfront. **Never offer less than £300.** Simon still approves every reply.
12. Never handle money, bank details, card details or passwords. Simon sends payment details himself.
13. **No links in first emails or follow-ups (changed 29 Dec 2026).** The Gmail connector rewrites every link and every web address it saves into `https://www.google.com/url?q=…`, in drafts and in what the recipient gets (checked again on 29 Dec in a sent follow-up's RAW source, plain-text and HTML parts). From a brand-new Gmail account, redirect links look like phishing, push mail into spam and show people a Google "Redirect Notice". So:
    - **First emails and both follow-ups: plain `body` only, no `htmlBody`, no links and no web addresses at all** (not even a bare domain like theirsite.co.uk, which gets linked too). Describe their site in words ("the website address on your Which? page").
    - Links go only in replies to people who asked to see their mock-up (the "Yes reply" below). There, pass `htmlBody` with your own links whose visible text is the address without `https://`, e.g. `<a href="https://previews--simonrobert-webdesign.netlify.app/p/<slug>/">previews--simonrobert-webdesign.netlify.app/p/<slug></a>`, plus a plain `body` with the same addresses written without `https://`. They will still go through Google, so when you show Simon the draft, also give him the text with the plain addresses so he can paste it into his own Gmail app instead if he wants the link to open directly.
    - Never copy a link out of an email or draft you read through Gmail: it comes back already wrapped. Build every link yourself from the slug.
    - The scheduled tasks' prompts still say "htmlBody with your own links" for first emails. That is out of date: this rule wins.
14. **The new-leads run works in the cloud** (Simon said yes on 7 Dec 2026). Use Firecrawl (`firecrawl_scrape`, `maxAge: 0`) for Which? Trusted Traders listings and business pages, Companies House and the businesses' own websites, and to check new preview pages load. Use the built-in browser on Simon's computer only if Firecrawl can't read a page and the computer is reachable. Fetch Which? pages one at a time.
15. **When emails go out (29 Dec 2026).** The Gmail account is new, so it must look like a person, not a bot. First emails and follow-ups are sent **only by the morning inbox run (8:48am), Monday to Friday, never from 20 December to 4 January**, at most **8 first emails a day** (follow-ups extra, at most 10), **one at a time with at least 3 minutes between sends** (`sleep 180` in the shell between calls). When Simon says go, don't send there and then: set Status **Approved** and the next morning run sends them. Never send in the evening or at night (the old batches went out at 10pm–midnight, ten in one minute).
16. **Check again right before sending (29 Dec 2026).** Just before sending a first email, open the business's website again with `firecrawl_scrape` (`maxAge: 0`). If the problem named in the email is gone, don't send it: set Status **To check** and tell Simon in one line.

## Run A: inbox check (8:48am and 4:48pm)

0. **Morning run only (Mon–Fri, not 20 Dec–4 Jan), first:** send the emails Simon has approved, as hard rules 15 and 16 say. For each lead with Status **Approved** (oldest first, at most 8): check Do not contact and Gmail (`to:<address>`) once more, re-check their site (rule 16), send the draft by draft id (`send_message` with `draftId`), then set Status **Preview sent** and **Date emailed** = today. Wait at least 3 minutes before the next one. Tell Simon in one line who got their first email.
1. **Sent emails:** search Gmail `in:sent newer_than:3d`. For every lead email Simon sent himself, set the tracker Status to **Preview sent** and fill **Date emailed**.
2. **Replies:** search `in:inbox newer_than:3d -from:me`. For each reply from a lead:
   - "stop", "no thanks", unsubscribe, or annoyed → straight away (no approval needed): add to **Do not contact** (business, email, date, reason), set Status **Not interested**, and remove their preview (delete `engine/data/<slug>.json`, run `check.py --prune`, push to both `previews` and `main`, see Git above). Draft the short "No problem, I won't email again" reply and ask Simon before sending it.
   - **"Yes" / "send it" / any interest → this is the most important thing in the whole business. Deal with it in this run, never later.** Draft the **Yes reply** (wording below, links as in hard rule 13), set Status **Replied**, and message Simon straight away: who it is, what they said, the draft, and the same text with plain addresses he can paste into his own Gmail app. If they ask to talk or for a call, the reply offers one ("send me a good number and time and I'll give you a call") and you tell Simon he needs to ring them within one working day. **Never answer a request for a call with "everything can be done by email"** (that is how Hammond Construction was lost, see Lessons).
   - "privacy" → draft a reply with the privacy notice link (`simonrobert-webdesign.netlify.app/privacy`, as in hard rule 13) and ask Simon.
   - Any other question → draft a reply using the Scripts tab, set Status **Replied** (or **Said yes**), show Simon what they said (short) and your suggested reply, and ask for his go-ahead before sending.
   - Out-of-office → note it in the tracker; do nothing else. **Bounce** (Mail Delivery Subsystem, "address not found", "blocked") → set Status **Bounced** and note why; never email that address again.
3. **Website enquiries:** read Netlify form submissions (`manage-form-submissions`, site id above). For each new one, add it to the tracker and draft a reply.
4. **Follow-ups (morning run only, same days and spacing as hard rule 15).** Simon approved the standard follow-up being sent without asking him (7 Dec 2026), and approves follow-up 2 for each batch when he says go to it. For each lead with Status **Preview sent**, where nobody from the business has replied, who isn't on Do not contact and hasn't bounced: get the thread, copy the recipient address from it, check it holds only our emails, then send in that thread with `send_message` (`replyThreadId` = thread id, `to` = that address, subject `Re: <original subject>`, plain `body` only, no links, see hard rule 13). At most 10 per run, 3 minutes apart.
   - **Follow-up 1:** 4+ working days after the first email, if the thread holds only the first email.
   - **Follow-up 2:** 10+ working days after the first email and 5+ after follow-up 1, if the thread holds only the first email and follow-up 1, and only for leads whose first email was the new short one (sent on or after 5 Jan 2027). Never a third.
   Tell Simon in one line who got a follow-up. 7 days after follow-up 2 (or 14 days after an old-style lead's only follow-up) with no reply, set Status **No reply**.
5. **Clean-up:** previews for leads marked No reply or Not interested for 90+ days get removed (the privacy page promises this).
6. Message Simon only if something needs him (emails to approve, someone said yes, a question you couldn't answer) or you sent emails. When he says go to a reply, send it by draft id and update the tracker.

## Run B: new leads (once a day)

1. Read the tracker (Email leads + Do not contact) so you don't repeat anyone. If 10 or more leads are still **Draft ready** (Simon hasn't approved them yet), build nothing new: just remind him in one line that they're waiting.
2. **Find businesses.** Which? Trusted Traders listings work well: `https://trustedtraders.which.co.uk/<trade>-in-<town>/` (trades: electricians, plumbers, roofers, builders, landscape-gardeners, painters-and-decorators, carpenters-and-joiners, tree-surgeons, driveways-and-patios). With Firecrawl each listing card shows the name, email, phone, rating and number of reviews (in the browser, each card also has a JSON-LD script with them). Keep names containing Ltd/Limited with **10+ reviews** (busy, established firms). **Look near Oxfordshire first** (Oxfordshire, Bucks, Berks, Northants, Warwickshire, Gloucestershire, Wiltshire), then further away. Business pages (`/businesses/<slug>/`) list the website, about text, services and reviews (`.review.site-review`, each with `meta[itemprop=ratingValue]` scores).
3. **Check the current website** (or confirm there isn't one). **Only contact them for a reason that costs them work** (29 Dec 2026): no website; site down, "Site not found", "domain for sale", or the Which? link opens someone else's site; spam or hacked pages; not built for phones (no viewport meta); no phone number, or a broken phone/email link; leftover template or placeholder text; or none of their Which? reviews anywhere on the site. Skip anyone whose only problems are small (a spelling mistake, an old year in the footer, a wrong company number) and skip "security warning" problems you only saw with Firecrawl (Firecrawl fails on some certificates that browsers accept). If the site is already good, skip them.
4. **Companies House:** confirm Active, note the company number and directors' first names (use the right first name in the email).
5. **Write the data file** `engine/data/<slug>.json` with `"mode": "preview"`. Copy the pattern in `engine/batches/batch17_make.py` (save each day's script as `engine/batches/batchNN_make.py`).
6. `python3 engine/check.py --prune` → commit → push to `previews` (see Git above). Netlify `get-project` only shows the main site, so confirm the branch deploy by opening every new Premium and Standard URL on the previews address with `firecrawl_scrape` (`maxAge: 0`): each must show the business's page, not "Page not found". If they don't load within ~10 minutes, check the Netlify Deploys page and tell Simon; don't draft emails with dead links.
7. **Draft the first emails** as Gmail drafts using the **First email** wording below, exactly (only the name, business and problem line change): plain `body` only, no links (hard rule 13). Subject: `<short business name> website`.
8. Add a row per lead to **Email leads** with Status **Draft ready**.
9. **Ask Simon for the go-ahead in the chat** (one SendUserMessage): a numbered list with, for each lead, the business, town, the one problem you found and the Premium preview link (for him to look at; it isn't in the email); then the email wording once. Say that **go** covers the first email and the two short follow-ups, all sent on weekday mornings. End with: "Reply **go** to send them all, or tell me which numbers to skip or change."
10. When Simon replies go (or names numbers), set those leads' Status to **Approved** (don't send now, see hard rule 15) and confirm in one line when they'll go out. Leave skipped ones as drafts and mark them **To check**.

## The emails (29 Dec 2026)

Short, no links, one easy question. Research behind it: replies peak with first emails under about 80 words and a soft yes/no question; 40–57% of replies come from follow-ups; new mailboxes should send under ~10 a day. Copy these exactly; only the parts in <…> change.

**First email** (subject `<short business name> website`)
> Hi <first name>,
>
> I'm Simon, a web designer in Oxfordshire. I found <business> on Which? Trusted Traders, and your reviews are brilliant.
>
> I had a look at your website and noticed <the one problem, in plain words, no web addresses>.
>
> So I've made you a free mock-up of a new site, using your Which? reviews. Shall I send it over? Just reply "yes".
>
> Thanks,
> Simon
> Simon Robert Web Design, Oxfordshire
>
> I got your email address from your Which? page and only use it for this. Reply "stop" and I won't contact you again, or reply "privacy" for my privacy notice.

No website: the problem line becomes `I couldn't find a website for <business> when I searched.` If the address came from somewhere other than Which?, change the last line to say where.

**Follow-up 1** (4+ working days later, same thread)
> Hi <first name>,
>
> Did you see my note about the mock-up I made for <business>? It puts your Which? reviews on the front page. Reply "yes" and I'll send it over.
>
> Thanks,
> Simon
> Simon Robert Web Design
>
> Reply "stop" and I won't contact you again.

**Follow-up 2** (10+ working days after the first email, same thread)
> Hi <first name>,
>
> Last one from me. If you'd like to see the <business> mock-up, just reply "yes". If not, no problem, and I won't email again.
>
> All the best,
> Simon
> Simon Robert Web Design
>
> Reply "stop" and I won't contact you again.

**Yes reply** (when they want to see it; links as in hard rule 13; Simon approves it)
> Hi <first name>,
>
> Here it is.
> Premium (£900): previews--simonrobert-webdesign.netlify.app/p/<slug>
> Standard (£400): previews--simonrobert-webdesign.netlify.app/p/<slug>/standard
>
> Both are one-off prices with 2 rounds of changes, and it can be live on your own web address within 7 days of your go-ahead. You'd buy the web address yourself (about £10 a year) so it's always yours. You pay half to start and half before it goes live. The photos are stock images for now, and I'd swap in your own.
>
> If it's easier to talk it through, send me a good number and time and I'll give you a call.
>
> Thanks,
> Simon
> Simon Robert Web Design
> Privacy notice: simonrobert-webdesign.netlify.app/privacy

(Previews emailed before 29 Nov live on `simonrobert-webdesign.netlify.app/p/<slug>` instead.)

## When someone says yes

Stop and tell Simon. The first go-live is done together: collect their logo, photos and details, switch the data file to `"mode": "live"`, create their own Netlify project, connect their domain and add a form notification email for the client.

The "Powered by Netlify" badge can only be turned off on a paid Netlify plan (Simon will upgrade after the first sale). Until then `site.js` detects the badge and lifts the phone call bar above it, so nothing is covered.

## Lessons from the 29 Dec review (read these)

What went wrong with the first ~120 emails (1 reply):
- **Spam signals.** A brand-new free Gmail account sent 10 near-identical emails within a minute, mostly between 10pm and midnight, each with 4 links rewritten into google.com/url redirects. One was blocked as spam by Virgin Media (New Century Landscaping) and one bounced (Manor Interiors). Many more probably went to junk. Fixed by hard rules 13, 15 and 16.
- **Too much in the first email.** ~170 words, two links, both prices and a privacy link before the person had shown any interest. Now: ~70 words, no links, no prices, one yes/no question.
- **Only one follow-up, and it went out on 23–24 December.** Now two short follow-ups, weekday mornings, never over Christmas.
- **The one warm lead was lost.** Hammond Construction (Jenny) replied on 25 Nov: "Can we book in some time to discuss… Can book in a slot next week". We said "everything is handled online", then didn't write again for 12 days, and then said "everything can be done by email" and listed prices. She went quiet. When someone asks to talk, offer a call the same day and Simon rings them.
- **Weak reasons.** Some emails led with small things (a typo, an old year, a wrong company number). Now only reasons that cost the business work (Run B step 3).
- **Far away.** Most leads were 100–250 miles from Oxfordshire. Look nearby first.
- **Approvals waited.** 18 drafts waited 8+ days for a go. Keep the go-ahead message short and clear.

Ideas that need Simon (cost money or his time), best first:
1. Ring warm leads himself the same day (the biggest single thing).
2. Buy a proper web address for the business (about £10 a year) and a matching email (for example with Google Workspace or Zoho), so emails and previews don't come from gmail.com and netlify.app.
3. A free Google Business Profile for Simon Robert Web Design.
