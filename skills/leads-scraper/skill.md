---
name: leads-scraper
description: >
  Scrape business and profile data from Google Maps, Facebook, and Instagram.
  Use when the user asks to scrape, find leads, or extract data from Google Maps
  (by category + location), Facebook pages (by slug), or Instagram profiles (by username).
  Triggers on /leads-scraper, "scrape [X] in [Y]", "find [business type] in [city]",
  "get leads for [X]", "scrape Google Maps", "scrape Facebook pages",
  "scrape Instagram accounts", "scrape these IG profiles", "get data from Facebook".
  Also runs portfolio-matched prospecting for the owner's E&I / energy-monitoring /
  asset-integrity / oil & gas consulting practice: "find leads for my consulting",
  "leads matching my resume/portfolio", "find clients for my services", "portfolio leads".
---

# leads-scraper

**NOT this skill:**
- Clutch/DesignRush/Legiit directory scraping, SEO-agency lead scoring, cold email drafts, or SEO agency campaign → use `/seo-leads-gen` instead.
- Deep intel on one target URL (client intake, prospect qualification) → use `/web-research` instead.

Trigger on:
- `/leads-scraper` (any platform)
- "scrape [X] in [Y]" | "find [business type] in [city]" | "get leads for [X]" | "scrape Google Maps" | "find [X] on Google Maps"
- "scrape Facebook [pages/page]" | "scrape these FB pages" | "get data from Facebook"
- "scrape Instagram [profiles/accounts]" | "scrape these IG accounts" | "get data from Instagram"

## What this skill does

Runs scrapers from `~/projects-mvp/scraper-skill/`:
- **Google Maps** → `scripts/pipeline_runner.py` — search by category + location
- **Facebook** → `scripts/social_pipeline_runner.py --platform fb` — scrape public pages by slug
- **Instagram** → `scripts/social_pipeline_runner.py --platform ig` — scrape public profiles by username

**Detect the mode first** from the user's message, then follow the matching section below: PORTFOLIO-MATCHED LEADS for leads matching the owner's resume, portfolio or services; otherwise GOOGLE MAPS, FACEBOOK or INSTAGRAM.

Pipeline: Query builder → Playwright scraper → Website enrichment → Export (JSON/CSV/XLSX) → optional Google Sheets upload.

**Capabilities:**
- **Google Maps enrichment** crawls business websites (homepage + /contact, /about pages) for emails, phones, and social links. Falls back to common email patterns (info@domain) when no email is found on the site.
- **Facebook scraper** navigates both the main page and /about tab for structured contact data (phone, email, address, hours). Includes retry with exponential backoff.
- **Instagram scraper** intercepts API responses for richer profile data (business email, phone, address, category). Extracts from embedded JSON and bio text. Includes retry with exponential backoff.

Working directory: `~/projects-mvp/scraper-skill/`

## Step 0: Preflight (every run)

```bash
cd ~/projects-mvp/scraper-skill && test -x .venv/bin/python && echo VENV_OK || echo VENV_MISSING
```

- `VENV_MISSING` → do not run any scraper. System `python3` lacks the dependencies. Show the setup commands from **Setup: Virtual environment**, and run them only after the user confirms.
- `VENV_OK` → run every command below with `.venv/bin/python`, not bare `python3`.

## Compliance guardrails

- **Facebook/Instagram with `--session-file`** uses the user's logged-in cookies. That is against Meta's terms and puts the account at risk of a ban. Say so before using a session file. Treat the cookie file as a credential: keep it outside the repo and never print its contents.
- **Personal data (RA 10173, Data Privacy Act).** IG/FB profiles and sole-proprietor listings often hold personal names, phones and emails. Keep exports local. Don't upload them anywhere public, and remind the user that cold outreach to individuals needs a lawful basis.
- **Google Sheets:** a *new* spreadsheet is shared privately with the one address in `GOOGLE_SHEETS_SHARE_WITH`, never by link (see Setup: Google Sheets). Don't add other people to it without the user's say-so.

---

## Lead Enhancement Per Record

Every lead — regardless of platform — gets a **quality score (0–6)** and a **completeness** summary computed at export time. These help the user prioritize outreach without manually inspecting every row.

### Quality Score Formula

| Signal | Points |
|---|---|
| `email` found on the site (`email_source = found`) | +2 |
| `email` guessed as `info@{domain}` (`email_source = guessed`, Maps only) | +1 |
| `phone` found | +1 |
| `website` found | +1 |
| `rating ≥ 4.0` (Maps only) | +1 |
| `reviews ≥ 50` (Maps only) | +1 |
| `followers ≥ 1,000` (FB / IG only) | +1 |
| `is_business_account = true` (IG only) | +1 |

Max score: Maps 6, **Facebook 5**, Instagram 6. Social links on Maps appear in `completeness` as missing but earn no points.

**Guessed emails:** with `--enrich`, a Maps record with its own website but no email found on the site gets `info@{domain}` and `email_source = guessed`. A guess earns +1 instead of +2, so it can't lift a lead into Tier A on its own, and `completeness` lists "verified email" as missing. The runner prints "(guessed - verify before sending)" next to it, and the XLSX has an "Email Source" column. In reports, always carry that label through. Exports from before the `email_source` field existed have no marker: label any email equal to `info@{website domain}` in them as "possibly guessed".

**Tiers:**
- **A (5–6 pts; FB: 5)** — contact this week; strong signals, likely reachable
- **B (3–4 pts)** — contact next week; partial data, worth a manual check
- **C (0–2 pts)** — low value; missing most contact fields

### Enriched Fields Per Platform

**Google Maps (`--enrich`):**
`name · address · phone · rating · reviews · category · website`
→ enriched: `email` + `email_source` (`found` when crawled from homepage + up to 4 contact/about pages; `guessed` for the `info@domain` fallback) · `social_media` (dict of up to 10 platforms found on the site: facebook, instagram, twitter, linkedin, tiktok, youtube, whatsapp, viber, telegram, github)
→ When the listed "website" is itself a platform URL (Facebook, Instagram, Twitter, TikTok, YouTube, LinkedIn, or a hosted builder like WordPress/Wix), it is not crawled and no email is guessed. A social-platform URL is stored under that platform in `social_media` instead.
→ computed: `quality_score · completeness` (e.g. `4/6 — missing: social links`)

**Facebook:**
`name · slug · followers · category · phone · email · address · website · hours`
→ computed: `quality_score · completeness` (e.g. `3/5 — missing: email, website`)

**Instagram:**
`username · display_name · bio · followers · following · posts · email · phone · website · category · is_business`
→ computed: `quality_score · engagement_hint` (followers-to-following ratio as a rough signal) · `completeness` (e.g. `2/5 — missing: email, phone, website`)

### Cross-Platform Merge Note

The scrapers do **not** merge across platforms. Each run exports its own file. Merge only when the user asks, as a manual step over the exported JSON: match records on `website` domain, take the best non-empty value per field, and recompute the score by hand. Say that the merged score is your computation, not scraper output.

---

# PORTFOLIO-MATCHED LEADS

Prospecting for the owner's own consulting services, not a generic scrape. Use it when the user asks for leads that match their resume, portfolio, or services.

The buyer segments live in `references/portfolio-segments.json` (single source of truth). Each segment has an `id`, `market` (PH/MY), `priority` (P1 direct buyer, P2 buyer or channel partner, P3 opportunistic), `service_lines`, Maps `searches`, `locations`, optional `filters` and a `note`. Read it at the start of every run. To add or retire a segment, edit that file, not this one.

| Market | P1 | P2 | P3 |
|---|---|---|---|
| PH | Hospitals · Universities/colleges · Manufacturing & industrial estates · Power plants · Refineries/LNG/fuel terminals | Electric cooperatives · Data centers · Malls/property/FM · Cold storage & food processing · Electrical contractors & engineering firms | Technical training centers |
| MY | Oil & gas operators and service companies | Engineering & EPC consultancies · Petrochemical & gas processing | O&G training providers |

## Step P1: Pick the batch

Ask, in one question, which markets and priorities to run. Default to **all P1 segments, first location of each, `--limit 20`**. Each search × location is one Maps run, so show the run count before going further. Above 12 runs, suggest splitting the work across sessions: Google Maps rate-limits repeated searches.

## Step P2: Preview and confirm

Show the run plan as a table (segment id · search · location · flags), then the usual "Proceed? (yes/no)". Use the Maps command template with `--format json` (the merge step needs JSON), plus `--enrich` and any segment `filters` (`min_reviews`, `min_rating`).

## Step P3: Run sequentially

Run the Maps commands one at a time, never in parallel, with about 60 seconds between runs. Claude Code blocks a standalone foreground `sleep`, so run the whole batch as **one** Bash call with `run_in_background: true`, which re-invokes you when it exits. Inside that call, chain the runs with the pause, write each run's output to its own log, and stop on a block:

```bash
cd ~/projects-mvp/scraper-skill && \
for run in "PH-HOSP|hospital|Metro Manila, PH|50|" "PH-ECON|electrical contractor|Cebu City, PH||4.0" "MY-OG|oil and gas company|Miri, Sarawak, Malaysia||"; do
  IFS='|' read -r seg search loc min_reviews min_rating <<< "$run"
  args=(--search "$search" --location "$loc" --limit 20 --enrich --format json)
  [ -n "$min_reviews" ] && args+=(--min-reviews "$min_reviews")
  [ -n "$min_rating" ] && args+=(--min-rating "$min_rating")
  log="scrape_output/batch_${seg}_$(date +%H%M%S).log"
  .venv/bin/python scripts/pipeline_runner.py "${args[@]}" > "$log" 2>&1
  grep -q "blocked the request" "$log" && { echo "BLOCKED at $seg"; break; }
  sleep 60
done
```

Each entry is `segment_id|search|location|min_reviews|min_rating` (leave a filter empty to omit it), with one entry per search × location. Keep the argument array: zsh doesn't word-split an unquoted variable, so a single `$extra` string would reach the scraper as one broken argument.

When it finishes, read each `batch_*.log`. Record `{segment_id}={json path from the "Files:" line}`. A log without a "Files:" line means no results; note it and move on. If the batch stopped at `BLOCKED`, report what finished and offer to resume the rest later.

## Step P4: Merge

```bash
cd ~/projects-mvp/scraper-skill && .venv/bin/python ~/.claude/skills/leads-scraper/scripts/merge_segment_runs.py \
  --segments ~/.claude/skills/leads-scraper/references/portfolio-segments.json \
  --run PH-HOSP=scrape_output/businesses_{ts}.json \
  --run MY-OG=scrape_output/businesses_{ts}.json \
  --out scrape_output/portfolio_leads_{YYYYMMDD}.xlsx
```

The merge removes duplicates by Place ID. A business found under several segments keeps its highest priority and lists every matching segment ID. Rows are sorted by priority, then quality score, and each row carries `service_lines` (the pitch angle) and an `Email Possibly Guessed` flag. The flag comes from `email_source` when the export has it, and from the `info@{website domain}` pattern for older exports.

## Step P5: Report and hand off

```
Portfolio leads: {N} unique from {runs} runs → {xlsx path}
  P1: {n} (A {a} / B {b} / C {c})   P2: ...   P3: ...
  {g} emails possibly guessed — verify before sending

Top 10 (P1 first, then score):
1. [{segment_id}] {name} — Tier {tier} · {service_lines}
   {phone} · {email}{" (possibly guessed)"} · {website}
```

Then offer the next steps:
- **Electric cooperatives (PH-ECOOP):** chain the merged `Facebook` column into the FACEBOOK SCRAPER (bare slugs) to get contact data the cooperatives post only on Facebook.
- **P1 Tier A leads:** `/web-research {website}` for one-target prospect qualification before outreach.
- **Qualified prospect:** `/proposal-tech` + `/proposal-comm` (Philippines variant for PH; Malaysia O&G variant for MY-*).
- **Scoping a won engagement:** `orchestrator-scope` agent (as-built, energy monitoring, SLD audit, digital twin work).

Segment notes to repeat in the report: large O&G operators buy through vendor registration and tenders, not cold outreach (MY-OG). Maps data on O&G firms is thin; LinkedIn is the stronger channel there, and this scraper does not cover LinkedIn.

---

# GOOGLE MAPS SCRAPER

Entrypoint: `.venv/bin/python scripts/pipeline_runner.py`

## Step 1: Extract parameters

From the user's message, extract:

| Parameter | Default | Notes |
|---|---|---|
| `search` | required | Business type keyword (e.g. "dental clinics", "restaurants") |
| `location` | required | City/province — auto-append ", PH" if Philippines context |
| `limit` | 30 | Max results. Cap at 200 for safety. |
| `min_rating` | none | Float 0–5 (e.g. 4.0, 4.5) |
| `min_reviews` | none | Integer (e.g. 50) |
| `enrich` | false | Enable if user says "with emails", "with website data", "enrich", "full data", "with contacts", "find emails" |
| `format` | xlsx | `json` / `csv` / `xlsx` / `all` |
| `sort` | rating | `rating` / `reviews` / `name` |
| `--sheets` | false | Enable if user says "to Google Sheets", "in Sheets", "upload to Sheets" |
| `--sheets-id` | none | Optional existing spreadsheet ID |
| `--sheets-title` | auto | Default: "{search} - {timestamp}" |

Philippines location rule: if the location is any PH city, province, or region (Manila, Cebu, Makati, Davao, Quezon City, Metro Manila, BGC, Taguig, Boracay, etc.), append ", PH" yourself before passing it. The script's own auto-append only knows a fixed list of names (it covers BGC, Boracay, Pateros and the Metro Manila cities, but not every town), so don't rely on it.

Non-PH locations: the script checks only the last comma-separated part, as a whole name (accents ignored, "City"/"City of" stripped), so "Phoenix, AZ", "Nagasaki" and "San Juan, Puerto Rico" are left alone. A bare name shared with a PH place, with no country (e.g. "San Juan", "Santa Rosa", "San Fernando"), still gets ", PH". For a non-PH place, always pass the country or state ("Santa Rosa, CA"). After the run, check the logged `URL:` line, and warn if ", PH" was appended.

---

## Step 2: Show preview and confirm

Before running, show the user:

```
About to scrape:
  Search: {search} in {location}
  Limit: {limit}
  Enrich: {yes/no}
  Format: {format}
  Google Sheets: {yes/no}

Command:
  cd ~/projects-mvp/scraper-skill && .venv/bin/python scripts/pipeline_runner.py \
    --search "{search}" --location "{location}" --limit {limit} [flags...]

Proceed? (yes/no)
```

Wait for confirmation before running.

---

## Step 3: Run the command

### Command template

```bash
cd ~/projects-mvp/scraper-skill && .venv/bin/python scripts/pipeline_runner.py \
  --search "{search}" \
  --location "{location}" \
  --limit {limit} \
  [--min-rating {min_rating}] \
  [--min-reviews {min_reviews}] \
  [--enrich] \
  --format {format} \
  --sort {sort} \
  [--sheets] \
  [--sheets-id "{sheets_id}"] \
  [--sheets-title "{sheets_title}"]
```

Only include optional flags when they have values.

### Prompt → flag mapping

| User says… | Flag |
|---|---|
| "get me 50 businesses" | `--limit 50` |
| "as a spreadsheet" / "xlsx" | `--format xlsx` |
| "as CSV" | `--format csv` |
| "all formats" | `--format all` |
| "with emails" / "with website data" / "enrich" | `--enrich` |
| "rated 4+" / "min rating 4" | `--min-rating 4.0` |
| "minimum 100 reviews" | `--min-reviews 100` |
| "sort by reviews" | `--sort reviews` |
| "sort by name" | `--sort name` |
| "to Google Sheets" / "upload to Sheets" | `--sheets` |
| "show browser" / "headed" | `--headed` |

---

## Step 4: Report results

The console summary prints tier counts and the top 5 with score, rating, address and email only. Get phone and website from the exported file: read the `.json` if one was written, otherwise the `.xlsx` with openpyxl. After the command completes, report:

```
Scraped {N} businesses
Saved to: {output_file_path(s)}
[Google Sheets: {url}]

Quality breakdown:
  Tier A (5-6 pts): {N} leads — contact this week
  Tier B (3-4 pts): {N} leads — worth a manual check
  Tier C (0-2 pts): {N} leads — low value / missing data

Top 5 (by quality score):
1. {name} — Score: {quality_score}/6 · {completeness}
   {rating}★ ({review_count} reviews) · {address}
   Email: {email or "not found"} · Phone: {phone or "not found"} · Site: {website or "none"}
...
```

---

## Setup: Virtual environment

The project uses a venv at `~/projects-mvp/scraper-skill/.venv`, and every command calls `.venv/bin/python` directly. It needs Python 3.10 or newer: system `python3` on this Mac is 3.9.6, and `mcp_install.sh` installs the MCP SDK (`mcp`), which requires 3.10+. If Step 0 reports the venv missing, run the following (after user confirmation):

```bash
cd ~/projects-mvp/scraper-skill
uv venv --seed --python 3.12 .venv   # --seed adds pip, which the install script calls
bash mcp_install.sh                  # sees the existing .venv; installs requirements, mcp, Chromium
```

The venv's Python lives under `~/.local/share/uv/python/`. If uv ever removes that version, `.venv/bin/python` breaks: delete `.venv` and run the two commands again.

---

## Setup: Google Sheets (one-time)

Required only when `--sheets` is used.

**Check first:**
```bash
echo $GOOGLE_SHEETS_CREDENTIALS_PATH
echo $GOOGLE_SHEETS_SHARE_WITH   # needed unless --sheets-id is passed
```

**If not set:**
```
Google Sheets upload requires a service account JSON.

1. Go to: https://console.cloud.google.com/iam-admin/serviceaccounts
2. Create a service account → download JSON key
3. Enable Google Sheets API and Google Drive API in your project
4. Run: export GOOGLE_SHEETS_CREDENTIALS_PATH=~/path/to/service-account.json
5. Run: export GOOGLE_SHEETS_SHARE_WITH=<your Google account email>
6. Add both to ~/.zshrc to persist

Then retry the scrape with --sheets.
```

Never proceed with `--sheets` if `GOOGLE_SHEETS_CREDENTIALS_PATH` is unset, or if `GOOGLE_SHEETS_SHARE_WITH` is unset and no `--sheets-id` is given. The runner exits before scraping in either case; surface the setup instructions instead.

**How the upload behaves (`scripts/sheets_exporter.py`), so tell the user before uploading:**
- Google Maps only. The FB/IG runner has no `--sheets` flag.
- **Without `--sheets-id`:** creates a new spreadsheet owned by the service account and shares it (editor, no notification email) only with `GOOGLE_SHEETS_SHARE_WITH`. It is never link-shared.
- **With `--sheets-id`:** the spreadsheet must already be shared with the service account's email as an editor; `GOOGLE_SHEETS_SHARE_WITH` is not used. The upload writes into a tab named `--sheets-title`. If that tab already exists, it is **overwritten from A1**, not appended. Use a new title to keep earlier data.
- The Sheets columns omit `quality_score` and `completeness`. Tiers live only in the local JSON/CSV/XLSX.

---

## Error handling

| Error | Action |
|---|---|
| "No results found" | Suggest broader search or different location |
| "Google Maps blocked" | Tell user to wait 5–10 minutes and retry |
| "playwright not found" / `ModuleNotFoundError` | Run setup (venv + `pip install -r requirements.txt` + `playwright install chromium`) |
| "Missing GOOGLE_SHEETS_CREDENTIALS_PATH" / "GOOGLE_SHEETS_SHARE_WITH, which is not set" | Surface Google Sheets setup instructions |
| Import errors | Confirm the command used `.venv/bin/python` and deps are installed |

---

## Examples

```bash
# Basic — 30 restaurants in Manila, XLSX output
.venv/bin/python scripts/pipeline_runner.py --search "restaurants" --location "Manila, PH" --format xlsx

# Lead generation — 100 dental clinics in Cebu, with email enrichment
.venv/bin/python scripts/pipeline_runner.py --search "dental clinics" --location "Cebu City, PH" \
  --limit 100 --enrich --min-rating 4.0 --format xlsx

# Market research — coffee shops sorted by review count
.venv/bin/python scripts/pipeline_runner.py --search "coffee shops" --location "BGC, Taguig, PH" \
  --limit 50 --enrich --sort reviews --format csv

# Upload to Google Sheets
.venv/bin/python scripts/pipeline_runner.py --search "hotels" --location "Boracay, PH" \
  --limit 30 --format xlsx --sheets --sheets-title "Boracay Hotels"

# Replay a previous run
.venv/bin/python scripts/pipeline_runner.py --config scrape_output/run_record_20260309_120000.json
```

---

## Output files

Results are saved to `~/projects-mvp/scraper-skill/scrape_output/`:
- `businesses_{timestamp}.json` — full nested JSON
- `businesses_{timestamp}.csv` — flat CSV, Excel-compatible
- `businesses_{timestamp}.xlsx` — styled spreadsheet with frozen headers
- `run_record_{timestamp}.json` — replay config

---

# FACEBOOK SCRAPER

Entrypoint: `.venv/bin/python scripts/social_pipeline_runner.py --platform fb`

## Step 1: Extract parameters

From the user's message, extract:

| Parameter | Default | Notes |
|---|---|---|
| `slugs` | required | Facebook page slugs or full FB URLs (e.g. `mycafe`, `facebook.com/mycafe`) |
| `format` | xlsx | `json` / `csv` / `xlsx` / `all` |
| `min_followers` | none | Integer filter |
| `sort` | followers | `followers` / `name` |
| `session_file` | none | Path to cookie JSON — ask user if they want authenticated scraping |

Always pass a bare slug: normalize URLs yourself, because the script only strips `http(s)://(www.)facebook.com/` and `facebook.com/`. Handle these by hand:
- `m.facebook.com/x`, `web.facebook.com/x`, `www.facebook.com/x` (no scheme) → `x`
- strip query strings and trailing paths: `facebook.com/x?ref=abc` → `x`
- `facebook.com/profile.php?id=123` has no slug. Tell the user that numeric-ID pages aren't supported.
If the user provides a file of pages, use `--input {file}`.

## Step 2: Show preview and confirm

```
About to scrape Facebook pages:
  Pages:    {slug1}, {slug2}, ...
  Format:   {format}
  Filter:   {min_followers? or "none"}
  Auth:     {session_file or "none (public data only)"}

Command:
  cd ~/projects-mvp/scraper-skill && .venv/bin/python scripts/social_pipeline_runner.py \
    --platform fb --slugs {slugs...} [flags...]

Proceed? (yes/no)
```

## Step 3: Run the command

```bash
cd ~/projects-mvp/scraper-skill && .venv/bin/python scripts/social_pipeline_runner.py \
  --platform fb \
  --slugs {slug1} {slug2} ... \
  --format {format} \
  [--min-followers {min_followers}] \
  [--sort {sort}] \
  [--session-file {session_file}] \
  [--headed]
```

Or from a file:
```bash
  --input {file_path}
```

### Prompt → flag mapping

| User says… | Flag |
|---|---|
| "scrape facebook.com/mycafe" | `--slugs mycafe` |
| "from this list / from a file" | `--input {file}` |
| "as a spreadsheet" | `--format xlsx` |
| "1000+ followers only" | `--min-followers 1000` |
| "I'm logged in / use my cookies" | `--session-file {path outside repo}` (warn about Meta ToS first) |
| "show browser" | `--headed` |

## Step 4: Report results

The console top 5 shows score, followers, category, email and website. Read phone from the exported file.

```
Scraped {N} Facebook pages
Saved to: {output_file_path(s)}

Quality breakdown:
  Tier A (5 pts): {N} — contact this week
  Tier B (3-4 pts): {N} — worth a manual check
  Tier C (0-2 pts): {N} — low value / missing data

Top 5 (by quality score):
1. {name} (@{slug}) — Score: {quality_score}/5 · {completeness}
   {follower_count} followers · Category: {category}
   Email: {email or "not found"} · Phone: {phone or "not found"} · Site: {website or "none"}
...
```

## Error handling

| Error | Action |
|---|---|
| Login wall detected | Tell user: "Facebook is showing a login wall for this page. Pass `--session-file` with your browser cookies for full data." |
| confidence_score = 0.0 | The page may be private or require login — surface this to the user |
| Blocked / captcha | Tell user to wait 10 minutes and retry with `--headed` to see what's happening |
| No results | Verify the page slug is correct by checking `facebook.com/{slug}` in browser |

---

# INSTAGRAM SCRAPER

Entrypoint: `.venv/bin/python scripts/social_pipeline_runner.py --platform ig`

## Step 1: Extract parameters

From the user's message, extract:

| Parameter | Default | Notes |
|---|---|---|
| `slugs` | required | Instagram usernames or full IG URLs (e.g. `mycafe_ph`, `@mycafe_ph`, `instagram.com/mycafe_ph`) |
| `format` | xlsx | `json` / `csv` / `xlsx` / `all` |
| `min_followers` | none | Integer filter |
| `sort` | followers | `followers` / `name` |
| `session_file` | none | Path to cookie JSON — ask user if they want authenticated scraping |

Strip leading `@` from usernames. For Instagram URLs, pass only the username: the script leaves query strings and trailing slashes in place, so `instagram.com/mycafe_ph/?hl=en` becomes `mycafe_ph/?hl=en` unless you strip it first.

## Step 2: Show preview and confirm

```
About to scrape Instagram profiles:
  Accounts: @{username1}, @{username2}, ...
  Format:   {format}
  Filter:   {min_followers? or "none"}
  Auth:     {session_file or "none (public profiles only)"}

Command:
  cd ~/projects-mvp/scraper-skill && .venv/bin/python scripts/social_pipeline_runner.py \
    --platform ig --slugs {usernames...} [flags...]

Proceed? (yes/no)
```

## Step 3: Run the command

```bash
cd ~/projects-mvp/scraper-skill && .venv/bin/python scripts/social_pipeline_runner.py \
  --platform ig \
  --slugs {username1} {username2} ... \
  --format {format} \
  [--min-followers {min_followers}] \
  [--sort {sort}] \
  [--session-file {session_file}] \
  [--headed]
```

Or from a file:
```bash
  --input {file_path}
```

### Prompt → flag mapping

| User says… | Flag |
|---|---|
| "scrape @mycafe_ph" | `--slugs mycafe_ph` |
| "scrape instagram.com/mycafe" | `--slugs mycafe` |
| "from a file" | `--input {file}` |
| "as a spreadsheet" | `--format xlsx` |
| "1000+ followers only" | `--min-followers 1000` |
| "I'm logged in / use my cookies" | `--session-file {path outside repo}` (warn about Meta ToS first) |
| "show browser" | `--headed` |

## Step 4: Report results

The console top 5 shows score, followers, engagement hint, email and link. Read phone, business-account flag and bio from the exported file.

```
Scraped {N} Instagram profiles
Saved to: {output_file_path(s)}

Quality breakdown:
  Tier A (5-6 pts): {N} — contact this week
  Tier B (3-4 pts): {N} — worth a manual check
  Tier C (0-2 pts): {N} — low value / missing data

Top 5 (by quality score):
1. @{username} ({display_name}) — Score: {quality_score}/6 · {completeness}
   {follower_count} followers · Business account: {yes/no} · Engagement hint: {ratio}
   Email: {email or "not found"} · Phone: {phone or "not found"} · Site: {website or "none"}
   Bio: {bio_preview}
...
```

## Error handling

| Error | Action |
|---|---|
| Login wall detected | Tell user: "Instagram is showing a login wall. Pass `--session-file` with your browser cookies." |
| confidence_score = 0.0 | Profile may be private or login-gated |
| not_found | Username doesn't exist — verify spelling |
| Blocked / try again later | Instagram rate-limited the scraper. Wait 15+ minutes. Try `--headed` to diagnose. |

## Output files (FB & IG)

Results saved to `~/projects-mvp/scraper-skill/scrape_output/`:
- `fb_{timestamp}.json / .csv / .xlsx` — Facebook pages
- `ig_{timestamp}.json / .csv / .xlsx` — Instagram profiles
- `run_record_{timestamp}.json` — replay config (use with `--config`)
