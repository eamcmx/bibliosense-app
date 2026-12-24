# bibliosense — User Guide

**Version 0.8.5 · Windows 10/11 (64‑bit)**

This guide takes you from a fresh install to your first complete analysis, your
first PRISMA‑screened core corpus, and your first Chronicle video. Every section is
a short checklist of what to click and what to expect.

---

## 1. Install

Pick one (both are the same app):

- **`bibliosense_0.8.5_x64-setup.exe`**: standard installer; adds a Start‑menu
  shortcut. Best for most users.
- **`bibliosense_0.8.5_x64_en-US.msi`**: for IT‑managed machines.

> **First launch may show a Windows SmartScreen notice** (the app isn’t
> code‑signed yet). Click **More info → Run anyway**.

Your saved analyses live in your user profile and your keys in Windows
Credential Manager — nothing is written elsewhere.

> **Upgrading from 0.8.4?** 0.8.5 checks AI statements about single papers more strictly. An
> analysis saved earlier keeps its old check: run it again before you use its AI text in a
> manuscript.
>
> **Upgrading from 0.7.4 or earlier?** 0.7.5 corrects statistics and AI text in
> the report. Analyses saved by earlier versions open with a **Legacy** badge;
> re-run them to get the corrected numbers, and regenerate any report you
> intend to use in a manuscript. The release notes list the affected sections.
>
> **Upgrading from 0.8.0 or earlier?** 0.8.4 corrects several statistics (Lotka's law, eras,
> the unfinished year, countries and institutions, cited works). Re-run an analysis before
> you use its numbers in a manuscript. The [changelog](../CHANGELOG.md) lists them.
>
> **Upgrading from 0.7.5?** Open the Report tab of a saved analysis to see its
> cited works as full references. Its numbers do not change until it is re-run:
> re-run it for the corrected growth and trend figures, emerging-theme
> significance, country shares, document types, institutions and keyword
> clusters, and regenerate any report you intend to use in a manuscript.

---

## 2. First launch

On first run you’ll see the **mode picker** with three ways to work:

| Mode | Use it when… |
|---|---|
| **Bibliometric** | You have (or will fetch) a set of records and want dashboards + a written report. |
| **Literature Review** | You’re curating a PRISMA‑screened core corpus — identification, screening, themes, and a flow diagram. |
| **Research Pilot** | You want the app to help you *design and run the search itself* across databases. |

You also get a **free 30‑day evaluation** — full functionality, no feature
gates. After that, a license key unlocks continued use (see §9).

### (Optional) Turn on AI
AI features (narrative report writing, relevance triage, screening
assistance, the in‑app assistant) are optional. For regular use, choose a Claude
subscription, your own key, or a free Groq key.

1. Open **Settings** (the gear, top‑right) or the **AI Enhancement** panel.
2. Choose a service:
   - **OVHcloud**: free, with no key and no account, and the service a new copy starts
     with. Do not count on it for an analysis: its documentation allows two requests a
     minute for each model, but on 23 December 2026, on the connection we tested, it
     answered one request for each model and then refused more until the new year.
     **Check that it answers** uses up a request too.
   - **Groq** (free key): answers quickly but admits 8,000 tokens a minute for
     each model, so calls are spaced (about 10 seconds a screened record, a minute
     for each group of 20 in the relevance screen); 100 requests a day for each
     model (Groq's published limit in December 2026), so about one analysis with AI a
     day. A request above 8,000 tokens is refused: with it the four narratives of
     the full report, the research‑gap digest, the assistant and Suggest themes
     (above about 25 records) fail, and so can document types when many records
     have no type.
   - **OpenRouter** (free key): 50 requests a day on its free models, enough for
     small jobs only (one analysis with AI can use them all). Its default, *Any free
     model*, lets OpenRouter pick a free model that is up; pick a named model if
     you need to cite one. OpenRouter passes your text on to the model's host.
   - **Claude (subscription)**, through the Claude Code app you are signed in to.
   - **OpenAI**, **Anthropic** or **Mistral** with your own key (Mistral has
     issued no free keys since September 2026; a key you have still works).

   For a key, paste it and press **Validate**. Validate checks two things: that
   the key is accepted, and that the selected model answers on your account (if
   the key is fine but the model is not included in your plan, it says so). The
   settings link to the page where each free key is made.
3. Toggle AI on. You can switch service or model anytime from the header.

**Model lists stay current.** The Claude lists start with *always the newest*
entries (Haiku, Sonnet, Opus, Fable), and the note under the list says which model
each is today. When a newer model comes out, bibliosense adds it to the list of
models it publishes (`catalog/models.json` in this repository), and your copy uses
it within a day, without an update. Fixed versions follow, for a report that must
stay on one model (an earlier pick of Claude Sonnet 5 now follows the newest
Sonnet: pick the version again to keep it). OVHcloud's and OpenRouter's lists come
live from the service; Groq's, OpenAI's and Mistral's once your key is saved. In a
review, the screening log records for each record the model that answered (with
*Any free model* it can differ from record to record; cite every model the PRISMA
report lists); an analysis records the model it asked for.

Without AI, all the core analysis still works: AI adds the written narrative and
assistance on top.

---

## 3. Research Pilot — let the app build your corpus

1. Choose **Research Pilot** and type your research question (or a rough topic —
   *Help me shape a question* proposes three; tick one, two or all of them, edit
   them, or add your own, one per line; the ones you pick, alongside every
   candidate it proposed, are recorded in the eventual report so the search
   strategy is fully documented from idea to final question). With several
   questions, each database gets one search written to cover them all; check that
   it does before you use it. Very different questions are better served by
   separate searches.
2. **PubMed** runs live and credential‑free. For **Scopus**, add your Scopus API
   key once via the **Settings gear → Search‑database API keys** (also IEEE if
   you have it); Scopus then runs live too — or switch it to **browser‑assisted**
   mode if you’re off‑campus or would rather export manually from your
   institution, without removing the key.
3. For each database, the app drafts a query and **tunes it against the live hit
   count** until it’s a sensible size — you watch the count move and accept when
   happy. Other databases give you a ready‑to‑paste query for your institutional
   browser, then you upload the export.
4. Click **Consolidate** — every database’s results are merged and de‑duplicated
   into one corpus, with every search recorded for your PRISMA appendix. Use
   **Save corpus to…** to keep a copy of the corpus file in a folder you choose
   (it is refreshed whenever you re-consolidate); **Show in folder** opens it.
   Consolidating also writes a **Fact-check audit (Excel)** of the search. It can
   say FAIL when a duplicate was removed while one export was being loaded,
   although the counts are right: the Checker sheet names the difference.
5. Continue straight into **Bibliometric analysis** or a **Literature Review**.

---

## 4. Bibliometric analysis

1. In **Bibliometric** mode, drop in your records (a Scopus, Web of Science or
   IEEE Xplore export, or the corpus Research Pilot built).
2. Review the **Corpus ready** summary (record count, year range, whether cited
   references are included), adjust analysis settings if needed (the options
   include *Research question this corpus was searched for*, used by the AI
   relevance screen; a Research Pilot corpus already carries it), and click
   **Run analysis**. A running analysis can be **cancelled** at any point.
3. Explore the interactive dashboards: keyword co‑occurrence, author /
   institution / country collaboration, citation impact, thematic map, research
   fronts, source productivity, and more.
4. Open the **Report** tab for the written narrative. Its first line says when
   the analysis ran and with which engine. Every number comes from the analysis
   itself; a statistic that does not hold on your corpus prints a caveat or
   *(not computable: reason)*, and the methodology section describes what
   actually ran. With AI on, every AI paragraph is checked against the tables it
   was given: a paragraph that cites a value absent from them is regenerated
   once and otherwise withheld with a visible note, and the report ends with an
   *AI generation log* (model, date and prompt version for each paragraph).
   A statement that rests on one paper is also read against that paper's abstract by the AI service you
   chose. It is taken out, with a note, when the abstract contradicts any part of it or mentions none
   of it. When the abstract supports one part and is silent on the rest, the statement stays, and the
   evidence workbook lists it as partly supported: a wrong detail that the abstract does not mention can
   still be printed. The check can still miss an error or take out a
   true sentence, so read the paper before you cite a statement.

### Cited works in full
The works your corpus cites most are printed as full references wherever the
report and the **Seminal refs** tab list them: title, authors, year,
journal or conference with volume and pages, DOI, the number of your records
that cite the work, and its abstract. Reference lists carry no author lists
and no abstracts, so the app looks those up (Scopus when you have a key, then
OpenAlex, arXiv, Crossref and Semantic Scholar). Each entry says what the
lookup supplied and on which date; an entry without an abstract says why.

- A lookup that got no answer is asked again when the report is rebuilt: press
  **Refresh figures** in the Report tab, or reopen the report after restarting the
  app or after saving an OpenAlex key.
- **Optional: your own OpenAlex key.** Without a key, OpenAlex gives everyone on
  the same network one small daily allowance, and on a campus it is often spent.
  A key is free at openalex.org: paste it under **Settings gear → Search‑database
  API keys → OpenAlex API key**, press **Test**, then **Save**.
- A corpus fetched with a version earlier than 0.7.5 (September 2026) may hold
  only the database's number for a cited work. It is shown as such ("title not saved with this corpus"); running
  the search again records the titles.

### AI relevance triage (optional, two‑pass analysis)
Turn on **relevance screening** and, before any dashboard is built, the AI
checks every record against the research question you stated (never against a
title the AI wrote itself; with no question the screen is skipped) and excludes what it judges
off‑topic — so the networks, trends, and counts you explore are computed on the
cleaned corpus, not diluted by papers that slipped through the search. Every
verdict (kept and excluded) stays visible: the **Overview tab’s “AI relevance
screening” card** shows the split, the reasoning behind each exclusion, and an
**Export‑CSV** button for the complete screening; the report opens with the same
identified → excluded → analysed counts. Screening a large corpus (many hundreds
of records) takes a few minutes with the Claude subscription or a paid key. A free
service is slower, and its daily limit can stop the screen part-way.

### Export
From the report/output area you can save:
- **Word (.docx)** and **Markdown** reports,
- the **Evidence workbook** (Excel): the numbers and statements of the report, each
  with the rule behind it; counted numbers carry a formula that recounts them from
  the records. *Leave the abstracts out* writes a copy for sharing,
- a standalone **dashboard page** (`dashboard.html`, beside the Word report) when you
  switch it on in the analysis settings (Outputs) before you run the analysis; the
  switch is off again when the app starts,
- figures as images,
- and (see §6) a **Chronicle video**.

---

### Patents (optional)
The **Patents** tab searches patents on your research question. You need your own free
key and secret from the European Patent Office: register at developers.epo.org, add an
app, wait for its approval, and paste both under **Settings gear → Search‑database API
keys**. The key has a weekly allowance.

1. The AI drafts the search and adjusts it to the number of results; you can edit it.
2. Fetch the patents (up to 2,000 families; the look-up of patent families stops after 20
   minutes, so in a large set some patents are left without it: the app shows how
   many got an answer).
3. **Write patent report** saves a Word report and its Excel workbook. It includes the
   papers of your corpus that the patents cite.

In a review, the PRISMA step has the same panel: patents can be screened against their
own criteria and, if you choose, shown in the diagram as records found by other methods.

---

## 5. Literature Review mode — build the core corpus (PRISMA 2020)

This mode takes you **up to the curated, PRISMA‑screened core corpus** — the
rigorous foundation your literature review is built on. The reading, synthesis,
and write‑up stay yours.

1. Choose **Literature Review** and set your research question(s).
2. **Identification** — bring in your search results (or carry them over from a
   bibliometric analysis / Research Pilot consolidation). If a prior bibliometric
   run already screened the corpus for relevance, those verdicts arrive here as
   a starting point for screening.
3. **Screening** — define inclusion/exclusion criteria; AI can assist
   title/abstract screening, and you make the final call on each record.
4. **Retrieval** — fetch full texts automatically: open‑access sources, plus
   direct publisher download (ScienceDirect) for Elsevier papers when your
   network is entitled. Then read each report and record
   your decision, **Eligible** or **Exclude** (naming the criterion it fails): a
   study counts as included only when you mark it eligible.
5. **Themes** — get suggested themes, organise included studies, and use
   **Pre‑qualify with AI** to flag studies that no longer fit a theme.
6. **Export** — a publishable **PRISMA flow diagram** (SVG + PDF + DOCX), a
   records table, and a **“Curated corpus (Zotero)”** export: your screened,
   theme‑tagged corpus as CSL‑JSON with stable citation keys plus a matching
   RIS that attaches any PDFs you downloaded — import into Zotero and
   everything lands with abstracts, tags, and keys intact.

   The PRISMA counts report records the screening never reached as such, not as
   screened and excluded. The curated export is exactly the PRISMA included set,
   with not-retrieved records listed in a separate file. Citation keys are
   assigned once and never change between exports. The year clause recorded for
   each database query is checked against the records and flagged when they
   disagree.

---

## 6. Chronicle video — the story of your field

1. From a completed bibliometric analysis, open **Chronicle** (Output tab) or
   “Export evolution video”.
2. Choose which **scenes** to include (timeline, keyword/author/institution/
   country/source races, co‑occurrence network, thematic drift, outro), set the
   **title**, and pick **captions** or a **neural voice‑over**.
3. Render and **Save** the MP4. A narrated video gets an Excel audit of what the voice
   says beside it.

It’s the fastest way to make a review land with an audience that won’t read the
full report.

---

## 7. The Library

Every analysis you run is saved to the **Library** (the books icon, top‑right) —
reopen, compare, rename, or delete past analyses and reviews at any time.
Analyses saved by a version before 0.7.5 show a **Legacy** badge: they open as
they were saved and keep their original report. Re-run them for the corrected
numbers.

---

## 8. The in‑app assistant

With AI enabled, chat with the assistant about **your specific dataset** — ask
what the busiest research fronts are, which authors bridge clusters, or to
explain a figure. It answers from your loaded corpus.

A line under each reply says which of its figures were found in the data, worked out
from it, not checked or not found. It tells you what could be checked, not whether the
reply is right. Conversations about a saved analysis are kept on your computer with that
analysis and deleted with it. **Save conversation with its audit** writes an Excel
workbook of the conversation.

---

## 9. Trial & licensing

- **Free 30‑day evaluation** begins on first launch — full features.
- For continued use, activate a **license key**: open the **About** dialog (or
  the trial screen) and paste your key into **Activate license**.
- **Need a license** (individual, lab, or institutional)? Reach out on
  **[LinkedIn](https://www.linkedin.com/in/emmanuel-merch%C3%A1n-444381105/)**.

---

## 10. Privacy

- Your **library, analyses and records are stored on your machine.**
- **AI features and online full‑text retrieval** reach the internet **only when
  you enable them**, using credentials you supply; live database searches run when
  you start them.
- API keys are stored in **Windows Credential Manager**, never in plain text.
- **AI services.** When AI is on, each step sends what it needs from your corpus
  (titles, abstracts, keywords, author names, institutions, venues, years,
  countries, cluster assignments and citation counts; your research question and
  search queries; in a review, also its questions and criteria) to the service you
  chose, directly from your computer: bibliosense has no server of its own.
  OpenRouter passes your text on to the host of the model. The free services
  (OVHcloud, Groq, OpenRouter) have their own terms: read them before you send
  unpublished work. The chronicle's narration script is written by your Claude
  subscription only when AI is on with the subscription chosen.
- **Patent search.** The patent search, with your EPO key and secret, goes to the European
  Patent Office; the key and secret go nowhere else. The AI service you chose receives your
  research question to draft the search and, for the AI notes and screening, the patents'
  titles, abstracts and applicants.
- **Chronicle voice.** A chronicle with a neural voice sends its narration text to Microsoft's online read-aloud service to be spoken (no key, no account); pick *Offline voice* to keep it on your computer.
- **The list of AI models.** While AI is on, and when you open a model list, the
  app reads the list of models published in this repository (`catalog/models.json`),
  at most once a day, and, for OVHcloud or OpenRouter, that service's public list of
  models. These requests carry the app's name and version (and, as any web request,
  your network address), nothing about your work. To stop the published list, set the
  Windows environment variable `BIBLIOSENSE_MODEL_CATALOG` to `off` and restart the
  app; the lists built into your version are then used (the services' own lists are
  still read when their model list is shown: OVHcloud's and OpenRouter's, and that of
  a service whose key you saved).
- **Cited works (on by default).** To print the works your corpus cites most as full
  references, the app sends the DOI, the Scopus or arXiv number, or the title (with
  the first author's surname) of up to 45 of them to OpenAlex, arXiv, Crossref,
  Semantic Scholar and, with your key, Scopus. This happens when an analysis is run
  and when its report is opened or refreshed, whether or not AI is on. Nothing about
  your own records, your question or your files is sent. The contact e-mail you set
  for open-access retrieval, if any, goes to OpenAlex and Crossref, which ask for
  one; an OpenAlex key goes to OpenAlex only, a Scopus key and institution token to
  Elsevier only; an NCBI key to NCBI only. To switch the lookup off, set the Windows
  environment variable
  `BIBLIOSENSE_REFERENCE_LOOKUP` to `off` and restart the app; cited works then
  show what your own data holds.

---

## 11. Troubleshooting

| Symptom | Fix |
|---|---|
| **SmartScreen blocks first launch** | *More info → Run anyway* (the app isn’t code‑signed yet). |
| **A database lane won’t run live** | PubMed needs no key; **Scopus needs your Scopus API key** (Settings gear). Some keys only return full records on a subscribing campus network — switch that lane to browser‑assisted instead. |
| **AI features greyed out** | Choose a service, then toggle AI on. |
| **"OVHcloud AI Endpoints asks to wait about … min"** | OVHcloud's limit without a key is used up. Choose another service in Settings; Groq's key is free. |
| **A cited work shows "Abstract not retrieved: a lookup service did not answer..."** | The catalogue was busy or its shared daily allowance was spent. Press **Refresh figures** in the Report tab later, or add a free OpenAlex key (Settings gear) and open the report again. |
| **Large corpus feels slow** | 8 GB RAM is recommended for >1000 records; analysis is heaviest on first run. With relevance screening on, a several‑hundred‑record corpus takes a few minutes for the triage pass alone with the Claude subscription or a paid key; a free service is slower. |

---

*Questions or feedback? Connect on **[LinkedIn](https://www.linkedin.com/in/emmanuel-merch%C3%A1n-444381105/)** · © 2026 Emmanuel A. Merchán‑Cruz. All rights reserved.*
