# Open items — Indiana MIP Tracker

FILE-STAMP: 2026-12-31 | rev 19

**Format contract: `Dexters-Dashboard/docs/OPEN-ITEMS-SPEC.md`.** These rows are rendered on
the dashboard's **Items** page alongside every other project's, so keep to the spec — a row
that drifts from it silently stops being indexed. This file records what is *outstanding*;
current state lives in `HANDOFF.md` (Doctrine Block v1.8 item 11 lanes).

Backfilled 2026-08-22 (Ty-ruled R5) by reading this repo's own `STATUS.md`/`HANDOFF.md` and
judging what was still live. Items recorded there but since closed were deliberately not
carried forward.

> **rev 19 (2026-12-31):** **MIP-11** and **MIP-19** closed; **MIP-21** (monthly roster check) built, scheduled and closed; **MIP-22** and **MIP-23** boarded. **MIP-18** rotated to [`docs/STATUS-ARCHIVE.md`](STATUS-ARCHIVE.md).
> **rev 17 (2026-10-22):** **MIP-18** closed (`p223r1`, the roster protocol) and **MIP-19** boarded (Update Profiles per member).
> Yesterday's closures (**MIP-12** to **MIP-17**) rotated verbatim to [`docs/STATUS-ARCHIVE.md`](STATUS-ARCHIVE.md)
> under spec rev 10 retention rule 2.
> **rev 16 (2026-10-21, same session):** **MIP-17** closed — `p222r4` keeps the first real source URL and
> renders sources as host-labelled links; records Ty's live Update Members test on Lebanon.
> **rev 15 (2026-10-21, same session):** **MIP-16** closed — `p222r3` spreads the log's Searched / Sources
> lines across members; records Ty's live Lebanon test (writes and grounded search both confirmed).
> **rev 14 (2026-10-21, same session):** **MIP-15** closed — `p222r2` wires Update Members / Update Profiles
> to the backend's @589 routes with live-search grounding; the browser overlay is gone. Corrects a MIP-14
> claim: `p222r1` did not send `tools` either.
> **rev 13 (2026-10-21, same session):** **MIP-14** closed — `p222r1`, Ty's second request of the day (Sales
> Disclosures as a launcher, Map, Zonda off, Schedule Builder, Jurisdictions split into Profiles and
> Hearings with Update Members / Update Profiles). **MIP-11** widened a second time.
> **rev 12 (2026-10-21, same session):** **MIP-13** closed — Ty chose the live build; `p221r2` ships the
> Land Presentation Map launcher. Nothing rotated: this file now holds exactly this session's closures.
> **rev 11 (2026-10-21):** **MIP-12** closed (build `p221r1` — the MRD as the launcher for the
> sibling apps: live Sales Disclosures frame, Video Console and Cropper buttons), **MIP-13** boarded
> for Ty (the Land Presentation Map URL — item 4 of the same request), and **MIP-11** widened by one
> more line of `CLAUDE.md` drift. The 2026-10-06 closure (**MIP-10**) rotated verbatim to
> [`docs/STATUS-ARCHIVE.md`](STATUS-ARCHIVE.md) under spec rev 10 retention rule 2.
> **rev 10 (2026-10-06):** **MIP-10** closed (the laptop-retirement git reconciliation) and
> **MIP-11** boarded. The 2026-08-23..08-29 closures (**MIP-1** to **MIP-9**) rotated verbatim to
> [`docs/STATUS-ARCHIVE.md`](STATUS-ARCHIVE.md) under spec rev 10 retention rule 2.

## Needs Ty — decisions and approvals

*Nothing outstanding.* (No table here deliberately — an empty header row is not a valid row under
the format contract.)

## Claude Code can execute — say the word

| ID | Owner | Item | Why it matters | Blocked by |
|---|---|---|---|---|
| **MIP-22** | TY | Run the first live **Update Profile** (one billed search, needs the operator token): open one member under Profiles, press Update Profile, accept or reject each result. | The button is tested with stubbed replies only; no real Gemini reply has passed through the new prompt. Ty chose to click it himself, 2026-12-31. | — |
| **MIP-23** | TY | Press **Update Members** (billed, one search per town) for the towns today's roster check flagged. Read by eye 2026-12-31: Greenfield council, McCordsville council, Cicero council, Lebanon PC. Flagged by the tool only: Cicero PC, Greenwood council, Bargersville, McCordsville PC, New Palestine, Cumberland PC. Detail: `mrd-ad682070b7/dossier/roster-check.md` (local only). | The official sites no longer list some members the MRD shows as current. | — |
| **MIP-20** | CC | Recount the app's write routes and rebuild the table in `.claude/rules/app-writes.md` (added 2026-12-22, rev 18; Ty ruled to board it). The table dates from August (23 routes); the page now has 50 distinct `action=` strings, reads included. | A stale write-route table misleads any session changing the backend calls. | — |

## Recently closed

| ID | Closed | What happened |
|---|---|---|
| **MIP-19** | 2026-12-31 | **`p257r1` (commit `c648397`), live on Ty's yes.** Update Profile sits on each member's own profile, one billed search per click. The page, not the model, decides what is shown: 12 allowed fields (Tier A and B), a real source page required, an official one for photo, INBiz, committee and disclosures, and a reply without search results is discarded whole. Tier C is never asked for and is dropped unseen by a word filter. Each result shows its source link and evidence date, with Accept or Reject; only Accept calls `set_member_profile`. Text results are added to the sheet cell with source and date, because the sheet has no per-field source column. The per-town Update Profiles button and the "AI Research Profile" block are removed. Accepted links stay gray until confirmed (AGD-290 rule, unchanged). Verified: `tests/profile-review.test.js` 8 of 8, click-through with stubbed replies (save, refused save, reject, unloaded profiles), `smoke.html` 13/20 with the seven documented no-token 403s. ⚠ No live search yet: **MIP-22**. |
| **MIP-21** | 2026-12-31 | **Monthly roster check built, proved by hand, scheduled on Ty's yes.** `tools/roster_check.py` compares the public roster snapshot with each official site: free, read-only, about 52 seconds for 36 towns. First run: 7 towns all found, 8 partly checked, 8 with missing names, 13 not checkable (4 sites refuse or fail, 7 show no list the tool can find, 2 have no site on record). App scheduled task `mrd-roster-check-monthly`, 6:45 AM on the 20th, first run 2027-01-20. Results: **MIP-23**. |
| **MIP-11** | 2026-12-31 | **Done (commit `1c58a48`).** The `MIP_Platform.html` header names no live build number and points at line 2 of the served file; `CLAUDE.md` rev 7 adds what the nav holds; `.claude/rules/served-build.md` no longer lists `sales_dashboard.html`. |
