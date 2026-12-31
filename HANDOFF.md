# HANDOFF — Indiana MIP Tracker (MRD front end)

HANDOFF-STAMP: 2026-12-31 | rev 15

> **Read first:** [`CLAUDE.md`](CLAUDE.md) → this file → [`docs/OPEN-ITEMS.md`](docs/OPEN-ITEMS.md).
> Backend coordinates: `C:\Users\ty\Claude_Code\indiana-agenda-tracker\ARCHITECTURE.md` §0 is the
> source of truth. rev 14 (2026-10-22, `p223r1`, the roster protocol) and earlier are in
> [`docs/HANDOFF-ARCHIVE.md`](docs/HANDOFF-ARCHIVE.md).

## One line

Build **`p257r1`**: Update Profile lives on each member's own profile, one search per click, nothing
saved without Accept. A free monthly roster check is scheduled for the 20th. Next: Ty's first live
click (**MIP-22**) and Update Members on the flagged towns (**MIP-23**).

## Live coordinates (probed 2026-12-31 on this desktop)

| Thing | State |
|---|---|
| Repo | `main` @ `c648397` plus this close-out commit, pushed; public remote `Wildhare1966/indiana-mip-tracker` |
| Served build | **`p257r1`** on both markers; `http://localhost:8778/mrd-ad682070b7/` answers 200 |
| Backend | not touched this session. Routes used: grounded `gemini_proxy`, `upsert_member`, `set_member_profile` |
| Operator token | `localStorage` `mip_auth_token`, per origin; none in the built-in browser pane |
| Scheduled task | `mrd-roster-check-monthly`, 6:45 AM on the 20th, first run 2027-01-20 |
| Board | `docs/OPEN-ITEMS.md` rev 19: **MIP-20** (CC), **MIP-22** and **MIP-23** (TY) open |
| Local only | `mrd-ad682070b7/dossier/` (gitignored): `roster-check.md` / `.json`, `profile-links.json`, `westfield.json` |

## What shipped this session

1. **MIP-19**, `p257r1`: `updateMemberProfile`, `gradeProfileReply`, `reviewProfileItem` and
   `renderProfileReview` in `index.html`; gate tests in `mrd-ad682070b7/tests/profile-review.test.js`.
2. **MIP-21**: `tools/roster_check.py` and its schedule.
3. **MIP-11**: no live build number in the `MIP_Platform.html` header; `CLAUDE.md` rev 7.

## Gotchas carried forward

- ⚠ **Accept adds to the current cell.** It refuses when the saved profiles have not loaded, or the
  cell would pass 2,000 characters (the backend cuts longer text without saying so).
- ⚠ **A profile is redrawn from `PROFILE_BY_KEY`.** A write must update that record, not just `mem`.
- ⚠ **Pending results live in this browser** (`mip_profile_review_v1`) until accepted or rejected.
- ⚠ **A name missing from a town's page is a lead, not a departure.** Never bypass a site that
  refuses the check (Fishers, Noblesville, Martinsville and Plainfield answer 403).
- ⚠ **The page grades every source** (`_sourceTier`); a change needs the town's own site or another
  `.gov` / `.in.us` page. ⚠ **Writes never retry**; the first `Unauthorized` stops them.
- ⚠ **`callGeminiProxy` forwards named fields only**; `grounding` lands on `callGeminiProxy.lastGrounding`.
- ⛔ **Do not re-embed the Sales Disclosures dashboard**; keep its launcher on `localhost`.
- ⚠ **Smoke fails, not skips, without a token** (13/20, seven 403s). ⛔ `*-ops.html` stay untracked.
  ⛔ `refreshHearings()` is not dead code. ⛔ Never `file://`. ⛔ Do not restore or delete
  `MIP_Platform.html`. ⚠ `indiana-mip-tracker` ≠ `indiana-agenda-tracker`.

## ✦ The reflective lesson

**Check for free before searching for money.** Most rosters can be confirmed by looking for the names
on the town's own page. The billed search is only for the towns where a name is gone.

## Next session

1. After Ty's first live click (**MIP-22**): tune the prompt or the private-fact filter on what came back.
2. **MIP-20**: recount the write routes in `.claude/rules/app-writes.md`.
3. Read the 2027-01-20 roster check; add official site addresses for the towns it could not check.

⛔ **Do not recreate `STATUS.md`.** It was retired deliberately (MIP-9).
