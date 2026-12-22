# STATUS archive — Indiana MIP Tracker (MRD front end)

`STATUS.md` was **retired on 2026-08-29** on Ty's ruling. Everything it held is preserved verbatim
below; nothing was edited on the way in.

## Why it was retired

Doctrine Block v1.8 **item 11** makes `STATUS.md` optional — *"a state snapshot, never a changelog;
OPTIONAL, and a repo whose `HANDOFF.md` already carries the coordinates may retire it, but only once
`HANDOFF.md` exists."* Both conditions held: `HANDOFF.md` exists (created 2026-08-28, now rev 5) and
carries the live coordinates in its own table.

The file had also stopped being a snapshot and become a changelog — rev-delta sections stacked
newest-first — and it was **stale in three ways that actively misled**:

| Claim in the retired file | Reality on 2026-08-29 |
|---|---|
| "Build **p151r2** on `main`" | served build was `p168r2` |
| "Pages remains enabled until the verification checklist passes" | Pages was disabled on/before 2026-08-16; **MIP-2** closed as MOOT on 2026-08-23 |
| `MIP_Platform.html` "(blanked…)" | 470,244 bytes, not blank |

This is not a new observation. **MIP-2**'s closing note records that the 2026-08-22 backfill read
this stale `STATUS.md` instead of the report sitting beside it, and calls that *"the whole thesis of
SYS-8."* The file misled a session, was corrected, and then misled the start of this one too.

## Where its live content went

Nothing load-bearing was lost. Before retirement, each rule was checked against the file that now
owns it:

| Rule in the retired file | Now lives in |
|---|---|
| Bump the build marker on line 2 **and** the `styles.css?v=` querystring on every deploy | `CLAUDE.md` → *What is actually served* (already migrated at rev 4) |
| This working copy is the source of truth for FE edits — edit in place, commit, push; no per-session temporary clones | `CLAUDE.md` → *What is actually served* (migrated at rev 5) |
| Do not commit secrets; the commit-time credential guard | `CLAUDE.md` → *This is a PUBLIC repo* |
| What this repo is / current state / next actions | `HANDOFF.md` (the item-11 lane for exactly this) |

The one line deliberately **not** carried forward is *"Read tokens embedded in the front end are
public by design"* — that describes the pre-AGD-22 world. There is no `DEFAULT_AUTH_TOKEN` in this
repo any more; the operator token is entered into `localStorage` and never committed.

---

# ⬇ Retired content, verbatim (STATUS-STAMP: 2026-08-23 | rev 4)

STATUS-STAMP: 2026-08-23 | rev 4

## Rev 4 delta — the auth token is gone from this public repo

- **AGD-22 shipped here** (the item lives in `indiana-agenda-tracker`; the code is this repo's).
  `mrd-ad682070b7/index.html` no longer contains `DEFAULT_AUTH_TOKEN`. It reads `mip_auth_token` from
  `localStorage` through `getAuthToken()`, entered once in a new **Settings -> Operator Access** card.
- **A sweep of this tree for 48-hex literals now returns nothing.** Also cleaned: the stale root
  `MIP_Platform.html` (blanked, and headed with a note that it is ~71 builds behind the served build and
  must not be "restored"), both `smoke.html` files (they now read the same localStorage key), and
  `arcgis/sync_tracked_projects.py` + `.ipynb`.
- ⛔ **This does not unpublish anything.** Public git history keeps the old token permanently — that is
  why rotation was the fix and the scrub is hygiene. The rotated value is inert.
- **Verified in the live browser**, not from the diff: public actions still answer at full size
  (149,875 B) with no token in the URL; the token rides only when the operator has entered one.
- Reading the dashboard is unaffected. **Operator actions stay inert until Ty enters the token**
  (AGD-29).


## Rev 3 delta — both open items closed as MOOT; the AGO clicks finally boarded

- **MIP-2 was false the day it was written.** It asserted "Pages is still serving this tracker."
  Probed three ways today: `gh api …/pages` → `404`, `gh api repos/… --jq '.has_pages'` → **`false`**,
  `curl -L https://wildhare1966.github.io/indiana-mip-tracker/` → `404`. And it was **already known** —
  `Dexters-Dashboard/reports/DOC-SWEEP_pages-cutover_2026-08-16.md:13` says so outright and proves it
  with a control probe against a second Pages site, so the 404s cannot be a network block. The 8/22
  backfill read this repo's stale `STATUS.md` and not the report beside it. **That is the whole thesis
  of SYS-8.**
- **MIP-1 closed with it** — the local-server path is not merely verified but in daily use.
- **The repo is still `public`, deliberately** — that half of decision D-B stands.
- **MIP-3 added:** the three AGO clicks (schedule the sync daily, disable the arborhomes sync, delete
  the dead-end wildhare `LeadsDeals`). Open since the 8/14 audit's D2, carried into X-4, and never
  boarded. It is the **shared upstream of EMAP-1**: supplying `AGO_TOKEN` regenerates the map once,
  but only the schedule keeps it current.


> **Note:** this repository is **public**. Keep this file free of tokens, IDs, local paths, and any
> operational detail that shouldn't be world-readable. Working notes belong in the private
> `indiana-agenda-tracker` repo, not here.

## What this repo is
The static front end for the Municipal Resource Dashboard (MRD). The application lives at
`mrd-ad682070b7/index.html`; `styles.css` and the two embedded dashboards sit beside it. Two
non-`main` branches carry published data snapshots consumed by the app at runtime.

The backend, pipelines, and all engineering documentation live in a separate private repository.

## Current state
- Build **p151r2** on `main`. Working tree clean; in sync with the remote.
- This working copy is the **source of truth** for front-end edits (established 2026-08-15).
  Edit in place, commit, push — no per-session temporary clones.
- Served locally for development on port 8778.
- A commit-time credential guard is active and was verified working on 2026-08-17: a staged
  credential-shaped string is blocked before it can be committed. The test fixture used for that
  verification has been removed.

## In progress
- Migration of the front end from GitHub Pages hosting to a local static server. Pages remains
  enabled until the verification checklist passes.

## Blocked
- Nothing.

## Next actions
- Complete the local-server verification checklist, then disable Pages.

## Conventions
- Bump the build marker on line 2 of `mrd-ad682070b7/index.html` **and** the `styles.css?v=`
  querystring on every deploy.
- Do not commit secrets. Read tokens embedded in the front end are public by design; treat
  everything else as private.

---

## Board closures rotated 2026-10-06 — closed 2026-08-23 to 2026-08-29

Moved **verbatim** out of `docs/OPEN-ITEMS.md` `## Recently closed` at the 2026-10-06 close-out
(`OPEN-ITEMS-SPEC.md` rev 10, retention rule 2: that section holds one session's closures). Nothing
was edited on the way in.

| ID | Closed | What happened |
|---|---|---|
| **MIP-9** | 2026-08-29 | **`STATUS.md` retired on Ty's ruling** — doctrine item 11 makes it optional *"once `HANDOFF.md` exists"*, and it does (rev 5, carrying the live coordinates in its own table). The file had stopped being a snapshot and become a stacked changelog, and was stale three ways that actively misled: build `p151r2` (served was `p168r2`), "Pages remains enabled" (disabled on/before 2026-08-16 — **MIP-2** closed MOOT 2026-08-23), and `MIP_Platform.html` "blanked" (470,244 bytes). Not a new fault: MIP-2's closing note already records the 2026-08-22 backfill reading this same stale file instead of the report beside it, *"the whole thesis of SYS-8"* — it then misled the start of this session too. Retired the item-11 way: content preserved **verbatim** in `docs/STATUS-ARCHIVE.md` under a note explaining why, plus a table mapping each live rule to the file that now owns it. One rule was still only in `STATUS.md` — *the working copy is the source of truth for FE edits; edit in place, no per-session clones* — and was migrated to `CLAUDE.md` rev 5 before deletion. One line deliberately dropped: *"read tokens embedded in the front end are public by design"*, which describes the pre-AGD-22 world. No external tooling read the file (hub-wide grep: only historical prose references). This repo now runs on two lanes. |
| **MIP-8** | 2026-08-29 | **Fixed — after the item's own premise turned out to be half false.** The item repeated `.gitignore`'s claim that *"canonical copies live in indiana-agenda-tracker/ops/"*. Probed before touching anything (doctrine item 14): that private `ops/` held **only `p168-ops.html`**, and a hub-wide `find` for `p16[0-3]-ops.html` returned **four hits, all of them in this repo**. The tracked public copies were the **only copies in existence** — untracking them first would have left them backed up nowhere. Sequence actually run: (1) **preserve** — the four copied to `../indiana-agenda-tracker/ops/` (private, clean tree, left uncommitted for Ty), sha256-verified after the copy; (2) **fix the guard** — `/p168-ops.html` + `/*-ops.html` replaced with a single unanchored `*-ops.html`, since a leading slash anchors to the repo root and `*` never crosses a `/`; `git check-ignore -v` now confirms it catches both `mrd-ad682070b7/tests/p160-ops.html` and root `p168-ops.html`; (3) **untrack, do not delete** — `git rm --cached` on all four, so they stay on disk and still serve at `:8778`, which is the whole point of them (same origin ⇒ they can read `mip_auth_token` from `localStorage`). All four still probe **200**, as does root `p168-ops.html`. The `.gitignore` comment was rewritten to record why the old patterns failed rather than just asserting the rule. ⛔ **Untracking does not unpublish** — they remain in this public repo's history, exactly like the old auth token. No rotation needed: they carry no token, and their one `/exec` URL is byte-identical to the served build's. |
| **MIP-7** | 2026-08-29 | **Done on Ty's ruling** — root `tests/smoke.html` deleted and the empty `tests/` directory removed. Identity re-verified by full sha256 immediately before deleting (`aac3e974…c01b31`, both copies, 10,634 B). Non-reference verified at the source of the doubt: the app's **▶ Run security self-test** link (`mrd-ad682070b7/index.html:316`) is `href="tests/smoke.html"` — **relative**, so it resolves to `mrd-ad682070b7/tests/smoke.html`, never the root copy. Post-delete probe: served path **200**, root `/tests/smoke.html` **404**. The surviving copy was then **run in-browser**: 10/10 sanitizer tests pass and "Unauthenticated call returns 403" passes; the authenticated case stays pending, correctly, because no operator token is in that browser profile. Its prose was corrected as the item anticipated — both the visible line and the inline-copy comment named `MIP_Platform.html`, the stale `p80r4` root copy, instead of the served build. The root is now down to files that are all load-bearing. ⚠ This item surfaced **MIP-8**. |
| **MIP-3** | 2026-08-29 | **Closed complete on Ty's ruling** — all three AGO clicks done: the `Projects` sync scheduled (ruled first, which broke the staleness chain feeding the Entitlement Reporter and, via Zonda, the `Entitlement_Map` that decision **D6** made the primary external vehicle), the arborhomes sync disabled, and the dead-end wildhare `LeadsDeals` deleted. **EMAP-1**'s shared upstream is no longer stale-by-default: supplying `AGO_TOKEN` regenerates the map once, but it is the schedule that keeps it current, and the schedule now exists. Open since the 2026-08-14 audit (decision **D2**), carried through **X-4**, boarded in the SYS-8 sweep, narrowed to two clicks earlier the same day and closed outright hours later. ⚠ Closed on Ty's report, **not on a probe from here** — this session has no AGO access. |
| **MIP-6** | 2026-08-29 | **Fixed — and the fix is not the one the item proposed.** The item offered "delete the button and `refreshHearings()`" as option 1. Deleting the function would have **broken four live callers**: `submitManualUrlAdd`, `submitRemoveUrl`, `rollbackManualEntry` and `submitFlagSummary` all call it to refresh the list after a successful Apps Script write. Three of the four sit inside `setTimeout` callbacks, where a `ReferenceError` is uncaught and silent. So this was **not dead code** — and because its `fetch` always threw, **none of those four writes has actually been refreshing the list**: the operator saw "✓ Saved" over a stale row. Shipped: the **button** removed from the topbar (it advertised "Re-fetch hearing records from Google Sheets" and could not do it), the function **kept** and reduced to the old success path, `location.reload()`; the vestigial `#refresh-btn` local-only hide at the boot handler removed. Build bumped **`p168r1` → `p168r2`** on both markers per the STATUS.md convention. Verified in-browser: page loads, 41 municipalities, `typeof refreshHearings === 'function'`, `#refresh-btn` absent, **zero console errors**. |
| **MIP-5** | 2026-08-29 | **Done on Ty's ruling** — root `dashboard.html`, `sales_dashboard.html`, `styles.css` and `Data/` (6 CSVs) deleted, and the empty `Data/` directory removed. Byte-identity re-verified by sha256 immediately before deleting, not taken from the item text: all three HTML/CSS files and **all six** CSVs matched their `mrd-ad682070b7/` counterparts exactly. Non-reference verified two ways: the served build's asset references are all **relative** (`styles.css`, `dashboard.html?theme=`, `sales_dashboard.html?theme=`), so they resolve inside `mrd-ad682070b7/`, and a `grep` for absolute-root `src="/` / `href="/` in the served directory returns nothing. Post-delete HTTP probe: `/mrd-ad682070b7/` + its three assets all **200**, root `/dashboard.html`, `/styles.css`, `/MIP_Platform.html` all **404** — nothing was reaching the root copies. ⚠ Root `tests/smoke.html` was **not** swept in (unenumerated) — boarded as **MIP-7**. |
| **MIP-4** | 2026-08-29 | **Header corrected; the file survives.** Ty first ruled "delete", then reversed to "correct the header instead of deleting" mid-session — the deletion was staged and un-staged, so `MIP_Platform.html` is intact and only its header block changed (one diff hunk at line 4, 30 insertions / 8 deletions, body untouched). The corrected block fixes every stale claim: live build `p151r2` → **`p168r2`**, "~71 builds behind" → **88 p-numbers**, and it records that the two `smoke.html` files reference this file **in prose only** (they inline-copy the sanitizers; nothing loads it). It also records a consequence MIP-5 created: this file's only asset reference is root `styles.css`, now deleted, so **it no longer renders standalone** — expected, since it is a reference artifact and not a runnable page. Closes with a maintenance line telling the next deploy to re-check the block, which is the whole lesson of this item. |
| **MIP-2** | 2026-08-23 | **MOOT — Pages was already off, and had been for at least a week.** Probed three ways today: `gh api …/pages` -> `404`, `gh api repos/… --jq '.has_pages'` -> **`false`**, `curl -L https://wildhare1966.github.io/indiana-mip-tracker/` -> `404`. It was **already known**: `Dexters-Dashboard/reports/DOC-SWEEP_pages-cutover_2026-08-16.md:13` states "Phase 5 already landed. Pages is off" and proves it with a control probe against a second Pages site, so the 404s cannot be a network block. ⚠ **This row was false the day it was written** — the 8/22 backfill read this repo's stale `STATUS.md` and not the report beside it, which is the whole thesis of **SYS-8**. The repo is still `public`; that half of decision D-B stands deliberately. |
| **MIP-1** | 2026-08-23 | Closed with **MIP-2**, which it existed only to unblock. The local-server path is not merely verified but **in daily use** — `serve-mrd.bat` binds `127.0.0.1:8778` and is started at login by `serve-mrd.vbs`. There are no longer two live surfaces for one tracker. |

## Board closures rotated 2026-10-21 — closed 2026-10-06

Moved verbatim from `docs/OPEN-ITEMS.md` rev 10 at the 2026-10-21 close-out (spec rev 10 retention rule 2).

| ID | Closed | What happened |
|---|---|---|
| **MIP-10** | 2026-10-06 | **Laptop-retirement git reconciliation — two divergent FE commits landed on `main` in sequence.** Probed first (doctrine item 14): `origin/main` = `4cebe80` (`p209r1`); local `main` carried unpushed `81cbe77` (`p210r1`, the one-retry-on-a-lost-read change, `index.html` only); the retired laptop's `943404b` (`p209r2`, Sales Disclosures dashboard to sales-disclosures `7236884`, `sales_dashboard.html` + the two `index.html` marker lines) sat on GitHub as `origin/laptop/943404b`. Both on `4cebe80`; neither contained the other. Ty-authorized: `main` rebased onto `943404b`; the only conflict was the two build-marker lines (line 2 and `styles.css?v=` on line 14), resolved to `p210r1` since the markers were already in sequence. The retry code merged without conflict. Result `4cebe80` → `943404b` → **`13d98a6`** (the rebased `p210r1`; `81cbe77` no longer exists on any ref). Checks: `index.html` byte-identical to `81cbe77`'s, `sales_dashboard.html` byte-identical to `943404b`'s, secret-pattern scan of `4cebe80..HEAD` clean. Served build at `http://localhost:8778/mrd-ad682070b7/` reads **`p210r1`** on both markers and both files hash-match `HEAD`; page renders 41 municipalities, `typeof refreshHearings === 'function'`. `tests/smoke.html`: **13 pass, 7 fail** — all 7 are token-gated suites returning `{"error":"Unauthorized","code":403}` because that browser profile holds no operator token, which `smoke.html` lines 39-41 document as the expected no-token result; all 10 sanitizer tests, both unauthenticated-403 checks and CSP integrity pass. Pushed as a fast-forward (`4cebe80..13d98a6`, `ls-remote` = local `HEAD`), then `laptop/943404b` deleted from GitHub (`ls-remote refs/heads/laptop/*` empty). GitHub Pages still off (`has_pages` false), so the local server is the only deploy. ⚠ The authenticated smoke suites were **not** exercised: that needs Ty's token in the browser profile. |

## Board closures rotated 2026-10-22 — closed 2026-10-21

Moved verbatim from `docs/OPEN-ITEMS.md` rev 16 at the 2026-10-22 close-out (spec rev 10 retention rule 2). One session: MIP-12 p221r1, MIP-13 p221r2, MIP-14 p222r1, MIP-15 p222r2, MIP-16 p222r3, MIP-17 p222r4.

| ID | Closed | What happened |
|---|---|---|
| **MIP-17** | 2026-10-21 | **`p222r4` (commit `a628982`) — source URLs from Update Members are kept and shown properly.** Found in Ty's screenshot: the model put several comma-separated URLs in the SOURCE cell, one of them a `vertexaisearch.cloud.google.com/grounding-api-redirect/…` link hundreds of characters long, so the CHANGED lines were walls of text and — because `p222r2` only accepted a cell that was exactly one URL — those rows got no `source_url` on the sheet. Now `_firstSourceUrl` takes the first URL in the cell that is not a grounding redirect (falls back to the redirect if that is all there is; strips trailing punctuation), that URL is written as `source_url`, and log lines carry it as a structured `{text, url}` rendered by `_srcLink` — a `noopener` link labelled by host (`lebanon.in.gov`), grounding redirects labelled `search redirect` or `<title> (redirect)`; the Sources line uses the same renderer. **Update Members live test by Ty, 2026-10-21 (City of Lebanon):** Confirmed 12 · Changed 2 · Departed 0 · New 2 · Unverified 0 of 14 on record, `saved 16`, grounded (queries + sources). CHANGED: Mike Kincaid Member → **President**, Dick Robertson President → Vice President, both with term 2024-2027; NEW: Morris Jones and Matt Reynolds on the plan commission (PC 7 → 9, tagged NEW · VERIFY). Checked by the session against `lebanon.in.gov/city-council`: it lists "Councilman Mike Kincaid (City Council President), District 1" and Robertson as District 4 without the title — the Kincaid change is real, Robertson's new title is likely but not in the text pulled; the two PC names were not checked. Verified in the page: the Lebanon-style cell → `https://www.lebanon.in.gov/city-council/` labelled `lebanon.in.gov`; redirect-only → labelled `search redirect`; `none` → empty; a synthetic entry rendered `CHANGED · … · lebanon.in.gov` and `NEW · … · search redirect` as links, Sources as `wfyi.org · in.gov (redirect)`. Served marker `p222r4`, `node --check` OK, `tests/smoke.html` 13/20 with the same seven no-token 403s. |
| **MIP-16** | 2026-10-21 | **`p222r3` (commit `61db228`) — the Update Profiles log no longer shows only the first member's searches.** Found in Ty's Lebanon screenshot: both `Searched:` lines listed eight Dick Robertson queries and the `Sources:` line leaned the same way, because `p222r2` concatenated every member's grounding in order and `appendMuniUpdateLog` capped queries at 8 and sources at 12 from the front. Now `_roundRobin(lists, max)` takes one item from each member's list in turn (unit-tested: `[[a1,a2,a3],[b1],[c1,c2],[d1]]` → `a1,b1,c1,d1,a2`; empty inputs → `[]`) before the caps, so a 14-member run shows eight members' queries and a spread of sources; dedupe still runs after. Update Members (one call) is unchanged. **Live test by Ty, 2026-10-21 (City of Lebanon, Boone):** two Update Profiles runs over 14 members — `saved 13` then `saved 14`, no failures; photos 2 then 3, social/campaign links 4 then 2; both entries carried `Searched:` queries and a `Sources:` line of member-specific pages (in.gov, the Lebanon messenger, Ballotpedia, goodparty.org, a member's business site), so the proxy forwarded the tool and Gemini searched live. Run-to-run variance (a photo or campaign site found in one run only) is the model; the sheet keeps the union because unpassed fields are never blanked. Update Members not yet clicked. Verified: served marker `p222r3`, `node --check` OK, a synthetic three-member entry rendered `Searched: q-a1 · q-b1 · q-c1 · q-a2` and sources `A1,B1,A2`; `tests/smoke.html` 13/20 with the same seven no-token 403s. |
| **MIP-15** | 2026-10-21 | **`p222r2` (commit `b0f6fbc`) — Update Members / Update Profiles wired to the backend (`indiana-agenda-tracker` @589, its AGD-234 contract).** Probed first: that repo's `main` carries `b779a2f`/`7ae0165`/`b4ff841` pushed with a clean tree; its `HANDOFF.md` records @589 and the FE call spec; from this machine an unauthenticated `upsert_member` answers `{"error":"Unauthorized","code":403}`. Found while wiring: **`p222r1` never actually sent `tools`** — `callGeminiProxy` built the body from six named fields, so the `tools:[{googleSearch:{}}]` the buttons passed was dropped FE-side as well as backend-side; MIP-14's claim that the request already carried it was wrong. Fixed: `callGeminiProxy` now forwards `opts.tools` and stores the proxy's `grounding` summary on `callGeminiProxy.lastGrounding`. **Writes:** new `mipMemberWrite(action, fields)` — `upsert_member` as a GET with the operator token on the query string (what `getWebAppUrl()` appends), `set_member_profile` as a `text/plain` JSON POST with `_token`; writes never retry (p210r1); anything but `{ok:true}` throws the backend's `error` text. Update Members writes one `upsert_member` per verdict (CONFIRMED → `status=current` + `confirmed_date`; CHANGED → the new role/party/term; DEPARTED → `status=departed`; NEW → `status=new` and the member joins the list; UNVERIFIED → no write), applies the change in memory only after the write succeeds, and stops writing at the first `Unauthorized`. Update Profiles writes one `set_member_profile` per member with whatever it found (photo_url https-only, photo_source, linkedin, facebook, twitter incl. handles, campaign_site, professional_background, civic_affiliations, other_public). ✕ remove photo clears `photo_url`/`photo_source` on the sheet. After any successful write the four warm caches (`mip_muni_data`, `mip_muni_data_ts`, `mip_member_profiles`, `mip_profiles_fetched_at`) are dropped so the next load re-reads the sheet. **Reads:** `mergeMemberProfiles` now also merges `photo_url`, `photo_source`, `civic_affiliations` (→ the Civic Affiliations block), `other_public`, `status` and `profile_updated` whether or not research ran; cards and the profile read status through `memStatus(mem)` (sheet `status` or an in-session `_status`). **Log:** every entry lists the grounding queries (`Searched: …`) and de-duplicated sources as `noopener` links, says `saved N · failed N`, and names a reply that carried no grounding as answered from memory. The `p222r1` localStorage overlay (`mip_member_overlay_v1`, `applyMemberOverlay`) is **removed** — a failed write is reported in the log, never kept quietly in the browser; `mip_muni_update_log_v1` (the log itself) stays browser-local. **Verified** at `http://localhost:8778/mrd-ad682070b7/` (served marker `p222r2`, `node --check` OK, 0 overlay references): from the page, `mipMemberWrite('upsert_member', …)` and `mipMemberWrite('set_member_profile', …)` both reach the live routes and throw `Unauthorized` with no token — the POST path included, which `curl` could not show (it gets a 411 on the Apps Script redirect); a synthetic `member_profiles` row with `status=departed`, `photo_url`, `civic_affiliations` and `other_public` produced the dimmed card, the photo attempt (falls back to initials), the Civic Affiliations text and the extra note; a synthetic log entry rendered `Searched: …` and one de-duplicated source link (`target=_blank rel=noopener`); Update Members with no token logged `Unauthorized` plus the Settings hint. `tests/smoke.html`: **13/20, 7 failed**, all `Unauthorized` 403 — unchanged; CSP integrity pass. ⚠ **Not exercised:** a grounded search and a real sheet write, both need the operator token in the browser profile — Ty's first click on Update Members is the live test; the log will show `saved N` and the sources. |
| **MIP-14** | 2026-10-21 | **`p222r1` (commit `685cd3e`) — Ty's second 2026-10-21 request, five items.** **(1) Sales Disclosures is a launcher now**, first in the Apps group, opening `http://localhost:8765/sales_dashboard.html` in a new tab; the `p221r1` frame, its CSP entries (`frame-src`/`connect-src` `localhost:8765`), the HEAD probe and the offline notice are all removed. Root cause of Ty's screenshots: the dashboard tests `window.self !== window.top` (its line 2372) and when FRAMED deliberately loads the PUBLISHED two-year CDN file (91,389 of 96,086 rows) and hides Tile Studio and Review records; standalone it loads the local six-year file (354,107 of 373,843). No frame could ever have matched the standalone tab. **(2)** Land Presentation Map button relabelled **Map**. **(3)** Zonda button commented out, view and `dashboard.html` retained for re-enable (same pattern as P96). **(4)** Schedule & Requirements relabelled **Schedule Builder**. **(5) Jurisdictions split** into **Profiles** and **Hearings** — two nav buttons that both activate `#view-muni`; `switchView` maps `profiles`/`hearings`/legacy `muni` onto it and sets `muniMode`. Hearings: title row + Public Hearings table + Tracked Projects rail, **no Municipality Summary**. Profiles: Summary + Council / Plan Commission tabs, no rails; the selected member's profile renders **inline below the member list at full width** (`#member-detail-inline`, header with 96 px photo-or-initials, sections in a fluid grid). Member cards carry a 32 px avatar. **Update Profiles** (left) and **Update Members** (right) sit at the far right of the tab row: Update Members asks Gemini (via `gemini_proxy`) to confirm the roster of both bodies and applies CONFIRMED/CHANGED/DEPARTED/NEW/UNVERIFIED — departed members dim with a `DEPARTED?` tag, new ones are appended with `NEW · VERIFY`; Update Profiles walks every member for PHOTO_URL, LinkedIn, Facebook, X, campaign site, professional background, civic affiliations. Results persist in a **browser overlay** (`localStorage` `mip_member_overlay_v1`, merged at every render by `applyMemberOverlay`) and every run writes a dated entry to an **Update log at the bottom of the Municipality Summary** with a ✕ Dismiss button (`mip_muni_update_log_v1`). CSP `img-src` gained `https:` for photos; a dead or wrong photo falls back to initials and the profile has ✕ remove photo. ⚠ **Honest limits:** the backend proxy does **not** forward the `googleSearch` tool, so both buttons run on model knowledge, not a live search (the request already sends `tools:[{googleSearch:{}}]` so it lights up the day the proxy forwards it, and every log entry says so); there is **no backend member write route**, so changes live in this browser only. Both are the backend follow-up proposed as a session card in `indiana-agenda-tracker`. **Verified** at `http://localhost:8778/mrd-ad682070b7/`: nav reads `Overview · Profiles · Hearings · Agenda Items · Youtube Items · Candidates · Jurisdiction Status · Tracked Projects · Tracked Topics · Schedule Builder · Sales Disclosures · Video Console · Cropper · Map · ⚙ Settings`; Profiles on Carmel: summary present, both buttons present, 9 council cards, profile of the first member rendered inline at 1,365 px wide with 7 sections, card highlighted; Hearings: no summary, 147 table rows, TP rail shown, `nav-hearings` active; sidebar click keeps the mode (Fishers stayed in Profiles); Update Members with no token logged `Unauthorized` plus the Settings hint under an auto-opened summary, Dismiss removed it and emptied storage; a test overlay produced the NEW tag, the dimmed departed card, the LinkedIn link, an attempted `https:` photo (no CSP violation; `ERR_NAME_NOT_RESOLVED` → initials) and the remove button; overlay then cleared. `node --check` on the three inline script blocks: OK. `tests/smoke.html`: **13/20, 7 failed**, all `Unauthorized` 403 — unchanged; CSP integrity pass. Console: no new errors beyond the intended unresolved test image. |
| **MIP-13** | 2026-10-21 | **Ty ruled: the live build.** `p221r2` (commit `11d5e9d`) adds **Land Presentation Map** → `https://map.wildhare.app/` as the third button of the top-bar Apps group (after Cropper, before Settings), through the same `openApp()` launcher — new tab, `noopener`, no `switchView`, no CSP change (new-tab launchers sit outside `frame-src`). Marker and `styles.css?v=` both bumped to `p221r2`; `styles.css` itself unchanged. Verified: served line 2 `<!-- MIP build p221r2 -->`; the nav reads `… Sales Disclosures · Video Console · Cropper · Land Presentation Map · ⚙ Settings`; clicking the button called `window.open` for `map.wildhare.app` — the desktop app's built-in browser pane **blocked that popup** (its rule: popups open only from the user's own clicks, never from automation), so the destination was not rendered there; a `curl` probe of the URL answers `302` to the Cloudflare Access login, which is the expected first sight for a browser not signed in to Access (named email allowlist). `tests/smoke.html` re-run: **13/20, 7 failed**, all `Unauthorized` 403 bodies — unchanged from `p221r1`. Console: no new errors; the only two were the stale dead-port lines from the `p221r1` simulation, still in the pane's buffer. The open row's text was: Choose the URL behind the **Land Presentation Map** launcher in the MRD top bar's Apps group: the live build `https://map.wildhare.app` (behind Cloudflare Access; recommended) or the local dev copy `http://localhost:8080/public/` (needs `python -m http.server 8080` in `C:\Users\ty\Claude_Code\Land_Presentation_Map`, which was **not** running on 2026-10-21). |
| **MIP-12** | 2026-10-21 | **`p221r1` — the MRD becomes the launcher for the sibling apps (Ty's 2026-10-21 request, items 1-3 of 4; commit `38b6c4d`).** Probed first (doctrine item 14): served marker `p220r1`; the embedded copy `mrd-ad682070b7/sales_dashboard.html` was 336,471 B dated 2026-10-06 while `C:\Users\ty\Claude_Code\Sales Disclosures\sales_dashboard.html` was 434,231 B at `c3eb983` (2026-10-20), served live on port 8765 — `curl -sI` gave `200`, `Cache-Control: no-cache`, no `X-Frame-Options`, no `frame-ancestors`; the dashboard reads `?theme=light\|dark` at its line 3088. **(1) Sales Disclosures:** `#sd-frame` now loads `http://localhost:8765/sales_dashboard.html?theme=…` through one constant, `SD_DASHBOARD_URL`, used by both the view init and the theme sync. It is `localhost`, not the brief's `127.0.0.1`, because that repo's own `Start Sales Dashboard.bat` states that review edits live in `localStorage` for the origin `http://localhost:8765` and `127.0.0.1` would show none of them. CSP `frame-src` and `connect-src` each gained `http://localhost:8765`. First open runs a `HEAD` probe (`no-cors`, `no-store`): reachable → the frame; refused → a plain notice naming `Start Sales Dashboard.bat` in `C:\Users\ty\Claude_Code\Sales Disclosures` with a Retry button. Tested by pointing the probe at a dead port and retrying: notice shown, then `offline:none, frame:block, src=…?theme=dark`. The stale copy was `git rm`'d after a grep showed its only remaining references were prose in `CLAUDE.md` line 72 and the archives (`tests/smoke.html`: 0 hits); the served path now answers `404`. **(2)(3) Apps group:** after Sales Disclosures and before Settings, a thin `.topbar-sep` divider, then **Video Console** → `http://127.0.0.1:8766/` and **Cropper** → `http://127.0.0.1:8756/`, each via `openApp()` = `window.open(url, '_blank', 'noopener')`; no `switchView`, no view element, no new dependency. **Verified** in the built-in browser at `http://localhost:8778/mrd-ad682070b7/`: served line 2 `<!-- MIP build p221r1 -->` and `styles.css?v=p221r1`; the Sales Disclosures tab renders the 10-20 build (title `Sales Disclosure — Validation Dashboard`, a **Tile Studio** button the 10-06 copy does not contain, `354,107 of 373,843 transactions`); the theme toggle re-requested `?theme=light` then `?theme=dark`, both `200`; Video Console opened `Market Video Console (local)` at `127.0.0.1:8766`; Cropper opened `127.0.0.1:8756` to a connection error because that server was not running (not started — not asked). ⚠ In the desktop app's built-in browser pane `window.open` navigated the **same** tab, and so did a plain `window.open(url, '_blank')` from the console (returned `null`) — that is the pane's popup handling, not the build's; Chrome opens a new tab. `tests/smoke.html`: **13/20, 7 failed**, every failure `{"error":"Unauthorized","code":403}` or its `Expected array, got: object` form — the documented no-token result, same count as 2026-10-06; sanitizers 10/10, CSP integrity pass. Console: no CSP violations from the build; the only two were the ones the dead-port simulation deliberately caused. Item 4 is **MIP-13**. Out of scope and reported only: Sales Disclosures' spare launch config names 8766 (the Video Console's port) and Permit-Resources documents 8770 (held by Tile Studio); Sales Disclosures binds `0.0.0.0`; auto-starting the four servers belongs in `C:\Users\ty\Claude_Code\_serve`; the MRD remains local to this desktop, unreachable from the laptop over Remote Control. |

## CLAUDE.md history moved out — rev 6, 2026-12-22 (hub SYS-151)

Moved word for word from `CLAUDE.md` when it was slimmed. Path-scoped rules went to
`.claude/rules/served-build.md` and `.claude/rules/app-writes.md`; the history below went here.

### The CLAUDE.md revision log, rev 1 to rev 5

> **rev 5** — `STATUS.md` **retired** on Ty's ruling (doctrine item 11); its content is preserved in
> [`docs/STATUS-ARCHIVE.md`](docs/STATUS-ARCHIVE.md) and its one un-migrated rule (edit-in-place)
> moved here. This repo now runs on two state lanes, not three.
> **rev 4** — MIP-8 shipped: the `.gitignore` guard actually works now, and the four operator
> consoles are untracked-but-served, with copies preserved in the private repo.
> **rev 3** — MIP-7 shipped and MIP-3 closed complete. Root is down to load-bearing files only; the
> single surviving `smoke.html` is now inside the served build. Adds the **`.gitignore` gap** warning
> (MIP-8).
> **rev 2** — MIP-4/5/6 shipped: flattened root, corrected `MIP_Platform.html` header, resolved
> `:8765`. Served build `p168r2`.
> **rev 1** — first stamped revision; the file predates the stamp. Added the **Data flow** section,
> corrected the claim that the ArcGIS sync scripts still live here, repointed Doctrine v1.7 → v1.8.

### Dated notes cut from rev 5

- From **Related projects**: "⚠ That 'canonical' claim was **half false until 2026-08-29** — `ops/`
  held only `p168-ops.html` while `p160`–`p163` existed nowhere but this public repo. MIP-8 copied
  them across; they are **uncommitted there**, awaiting Ty." Probed 2026-12-22: all five consoles
  are now committed in `indiana-agenda-tracker/ops/` (last touched by `baf80e8`, P217).
- From **Map**: "Doctrine Block v1.8 item 11" (the block is now v1.17; item 11 still governs).
- From **What is actually served**: "build **`p168r2`**". Served build on 2026-12-22 was `p251r2`.
- From the `MIP_Platform.html` section: "**88 p-numbers behind**" and "that header is now accurate"
  — both true on 2026-08-29, both stale by 2026-12-22.
