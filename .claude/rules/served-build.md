---
paths:
  - "mrd-ad682070b7/**"
  - "serve-mrd.*"
  - "MIP_Platform.html"
  - "*-ops.html"
  - ".gitignore"
---

# Served build — deploy, self-test, consoles, the root trap

Moved word for word out of `CLAUDE.md` (rev 6, hub SYS-151, 2026-12-22). Only the build number was
corrected: `CLAUDE.md` rev 5 still named `p168r2`; the served marker read `p251r2` when this file
was written. Trust `mrd-ad682070b7/index.html` line 2, never a number written in a doc.

## What is actually served

**`mrd-ad682070b7/index.html`** — served at `http://localhost:8778/mrd-ad682070b7/` by
[`serve-mrd.bat`](../../serve-mrd.bat).

```bash
./serve-mrd.bat
```

Idempotent: starts nothing if something already listens on 8778. Binds `127.0.0.1` only. Uses
`python.exe` with a hidden window — **not `pythonw`**, whose console-less stderr crashes
`http.server` per request. (Since 2026-09-22 it runs `serve-mrd.py`, the same server plus
`Cache-Control: no-store` on HTML; see the comment in `serve-mrd.bat`.)

**Everything the app needs lives inside `mrd-ad682070b7/`** and is referenced **relatively** —
`styles.css`, `dashboard.html`, `sales_dashboard.html`, `Data/`, `tests/smoke.html`. There are no
absolute-root asset paths. That is what made the MIP-5 and MIP-7 root cleanups safe, and it is what
to re-verify before moving anything.

**Bump the build marker on every deploy** — line 2 (`<!-- MIP build pNNNrM -->`) **and** the
`styles.css?v=` querystring on line 14. Both, together.

**The security self-test** is `mrd-ad682070b7/tests/smoke.html`, reachable in-app from Settings via
**▶ Run security self-test**. Its sanitizers are an **inline copy** of the served build's — nothing
is imported at runtime, so keep them in sync by hand. Run it before shipping.

**The `*-ops.html` consoles beside it are served but NOT tracked** (MIP-8). They must stay on disk
and on this origin — that is how they read `mip_auth_token` from `localStorage`. Do not "restore"
them to git to make them safe; back them up to `../indiana-agenda-tracker/ops/` instead.

## `.gitignore` — keep `*-ops.html` unanchored

✅ **`.gitignore` now works at any depth** (MIP-8, fixed 2026-08-29). It was two root-anchored
patterns (`/p168-ops.html`, `/*-ops.html`) that matched nothing in a subdirectory, which is how four
`*-ops.html` consoles came to sit tracked and public in `mrd-ad682070b7/tests/`. It is now one
unanchored `*-ops.html`. **Do not re-add a leading slash** — that is the exact bug.

⛔ **The four consoles remain in this repo's public history.** They were *untracked*, not deleted —
untracking unpublishes nothing, same as the token. No rotation is needed: they carry no token (all
read `mip_auth_token` from `localStorage`) and their one `/exec` URL is byte-identical to the served
build's.

## ⛔ `MIP_Platform.html` at the root is a trap

470 KB of build **`p80r4`**, not served, far behind the live build. **Do not "restore" it.**

Ty ruled on 2026-08-29 (MIP-4) to **correct its header rather than delete the file**. That header
names the live build, says who references it, and carries a maintenance line telling the next
deploy to re-check it. ⚠ It still names `p168r2` as live (probed 2026-12-22, served is `p251r2`):
the maintenance line has not been followed since. Trust `mrd-ad682070b7/index.html`'s own marker
anyway.

⚠ **It no longer renders standalone.** Its only asset reference is root `styles.css`, deleted under
MIP-5. Opening it gives an unstyled page — expected, not a fault. It is a reference artifact.

Its only referrer is now `mrd-ad682070b7/tests/smoke.html`, and **only in prose** — the root
`tests/smoke.html` that was the second referrer was deleted under MIP-7, and the surviving copy's
prose has been corrected to name the served build instead.

## `refreshHearings()` is load-bearing — not dead code

✅ **`http://localhost:8765/api/refresh-hearings` is gone** (MIP-6, 2026-08-29). It called a
pre-P150 local server started by `Start_MIP.bat`, which exists nowhere under
`C:\Users\ty\Claude_Code`; port 8765 now belongs to `../Sales Disclosures`' static `http.server`,
so the call reached **another project's server**. The topbar button was removed.
⚠ **`refreshHearings()` itself was KEPT** — four write paths call it after a successful `/exec`
write, three of them inside `setTimeout` where a `ReferenceError` would be silent. It is now just
`location.reload()`, the old success path. **Do not "clean up" this function as dead code.**
Do not restore the button without a real backend route behind it.
