FILE-STAMP: 2026-12-31 | rev 7

> **rev 7** — adds "What the nav holds" (closes MIP-11). **rev 6** — slimmed under hub SYS-151. Path-scoped rules moved word for word to
> [`.claude/rules/served-build.md`](.claude/rules/served-build.md) and
> [`.claude/rules/app-writes.md`](.claude/rules/app-writes.md); the rev 1–5 log and dated notes to
> [`docs/STATUS-ARCHIVE.md`](docs/STATUS-ARCHIVE.md). Stale build number `p168r2` dropped.

# CLAUDE.md — Indiana MIP Tracker (MRD front end)

The **front-end repo** for the MRD (Municipal Resource Dashboard). Holds the served build and the
published data lanes. The backend that feeds it lives in a **different repo**. The ArcGIS sync
scripts are **no longer here** — see [`arcgis/README.md`](arcgis/README.md) and the Data flow section.

## ⛔ This is a PUBLIC repo

`https://github.com/Wildhare1966/indiana-mip-tracker` — public. Never commit a token, a key, or
client-confidential material. The global pre-commit guard at `C:\Users\ty\.githooks\pre-commit`
catches vendor prefixes, exactly-48-hex runs, and secret-named assignments, but it is a net, not a
licence.

**Git history permanently holds a previously-committed auth token.** Rotation was the fix; the
scrubbed value is inert. A scrub does not unpublish anything — do not re-run one expecting it to.

**`.gitignore`'s `*-ops.html` must stay unanchored — never add a leading slash** (MIP-8). Four
consoles also remain in public history; untracking unpublishes nothing. Detail:
[`.claude/rules/served-build.md`](.claude/rules/served-build.md).

## ⚠ Name collision — fully qualify, always

`indiana-mip-tracker` (this repo, the **front end**) and `indiana-agenda-tracker` (the **Apps Script
backend**, private, where the open items and session numbering live) are one word apart. Doctrine
item 15: an unqualified path is an unverified path. Confirm which repo you are in before editing.

## Map

There is no `README.md`. Read this file → [`HANDOFF.md`](HANDOFF.md) →
[`docs/OPEN-ITEMS.md`](docs/OPEN-ITEMS.md). Architecture and live backend coordinates live in
`../indiana-agenda-tracker/ARCHITECTURE.md` **§0**, which is the source of truth for `@NNN` / `pXXX`.

Path-scoped rules load when you touch those files; read them whole before a deploy:

| File | Covers |
|---|---|
| [`.claude/rules/served-build.md`](.claude/rules/served-build.md) | `serve-mrd.bat`, build-marker bump, smoke self-test, `*-ops.html` consoles, `.gitignore`, the `MIP_Platform.html` trap, why `refreshHearings()` stays |
| [`.claude/rules/app-writes.md`](.claude/rules/app-writes.md) | every `action=` write route to the backend, Gemini egress, the `data-sales` CDN relay, retired outbound paths |

## What is actually served

**`mrd-ad682070b7/index.html`** — its line 2 marker is the build; trust it over any number in a
doc — served at `http://localhost:8778/mrd-ad682070b7/` by [`serve-mrd.bat`](serve-mrd.bat).

⛔ **Never open the app as `file://`.** A `file:` page sends `Origin: null`, which makes the Apps
Script `/exec` POST redirect 404, and the page's CSP (`default-src 'self'`) cannot match a `file:`
sibling, so `styles.css` and both embedded dashboards are refused.

**Bump the build marker on every deploy** — line 2 **and** the `styles.css?v=` querystring on
line 14, together. **Run `mrd-ad682070b7/tests/smoke.html` before shipping.**

**What the nav holds.** Profiles and Hearings are two doors into one DOM (`#view-muni`, switched by
`muniMode`). Sales Disclosures, Video Console, Cropper and Map are **launchers** that open a new tab,
not views, and the Sales Disclosures dashboard is never framed. The Zonda button is retired; its view
is kept. The page's CSP allows `img-src https:` so member photos can load.

**This working copy is the source of truth for front-end edits** (established 2026-08-15). Edit in
place, commit, push — **no per-session temporary clones.**

⛔ **`MIP_Platform.html` at the root is a stale `p80r4` copy, not served. Do not "restore" it.**

## Data flow — ⚠ the REPO only receives; the APP writes

A recurring misreading. Split the two.

### Repo level — inbound only ✅

Verified 2026-08-29: **nothing in this repo pushes to any other repo or project.** One remote
(`origin` → `indiana-mip-tracker.git`), no `.gitmodules`, no `.github/workflows`, and zero hits for
`git push` or `api.github.com` anywhere in tracked content. Both non-`main` branches are written
**by outside projects**:

| Branch | Written by | Direction |
|---|---|---|
| `data` | `../indiana-agenda-tracker/apps-script/P118_CdnSnapshots.js` — force-orphan commit, one commit forever, no history | **inbound** |
| `data-sales` | the `../Sales Disclosures` Python pipeline (`sdf-refresh` skill) | **inbound** |

Never publish to `data` by hand: P118 force-orphan-commits it on a cron and your commit disappears.

### Application level — this build is the primary WRITE surface into the backend ❌

`mrd-ad682070b7/index.html` carries dozens of side-effecting `action=` routes against the Apps
Script `/exec` in `indiana-agenda-tracker`, including a Gemini egress (`gemini_proxy`) and a
document upload. It is *where the backend's data gets edited from* — not a read-only viewer. Every
one is gated by the operator token below. Route list and the `data-sales` CDN relay:
[`.claude/rules/app-writes.md`](.claude/rules/app-writes.md).

## Branches — three data lanes, do not cross them

| Branch | Purpose |
|---|---|
| `main` | the front end |
| `data` | P118's data lane |
| `data-sales` | the **Sales Disclosures** lane — that project publishes here (`../Sales Disclosures`) |

`remotes/origin/claude/*` branches are agent scratch, not lanes.

## Operator access

Operator actions are inert until Ty enters a token. It is read from `localStorage` key
`mip_auth_token` via `getAuthToken()`, entered once under **Settings → Operator Access**. Reading the
dashboard is unaffected and needs no token. There is no `DEFAULT_AUTH_TOKEN` in this repo any more —
do not reintroduce one "for convenience."

The token is stored **per origin** — one set on `http://localhost:8778` is not visible to a page
served from anywhere else.

## Related projects

- **`../indiana-agenda-tracker`** — the Apps Script backend + `ARCHITECTURE.md` §0. Receives every
  write the app makes. Canonical home of the `*-ops.html` consoles (`ops/`) and of the ArcGIS sync.
  Session numbering (`P<N>`) and most open items live there.
- **`../Sales Disclosures`** — a separate local Python pipeline; embedded here as the Sales
  Disclosures tab, publishing to the `data-sales` branch and re-reading it for its AGO sync. **Owns
  port 8765.**
- **`../presentation`** — the MRD explainer video toolkit, which records against the local server URL
  above.

## Session workflow

Start with `/warmup`, end with `/kickoff`. **Two** state lanes per doctrine item 11:
[`HANDOFF.md`](HANDOFF.md) = where this stands now · [`docs/OPEN-ITEMS.md`](docs/OPEN-ITEMS.md) =
what is outstanding. Public remote on `main` — never push without checking for secrets.

⛔ **`STATUS.md` was RETIRED 2026-08-29** on Ty's ruling — item 11 makes it optional once
`HANDOFF.md` carries the coordinates, and it had degenerated into a stale changelog that misled two
separate sessions (see **MIP-2**, and the retirement note in
[`docs/STATUS-ARCHIVE.md`](docs/STATUS-ARCHIVE.md), which holds its content verbatim).
**Do not recreate it.** A snapshot claim belongs in `HANDOFF.md`; history belongs in an archive.
