---
paths:
  - "mrd-ad682070b7/index.html"
  - "mrd-ad682070b7/*.html"
  - "arcgis/**"
---

# The APP writes — backend routes, egress, the CDN relay, dead paths

Moved word for word out of `CLAUDE.md` (rev 6, hub SYS-151, 2026-12-22). `CLAUDE.md` keeps the
one-line summary: the **repo** only receives; the **app** is the primary write surface into the
backend.

## Application level — this build is the primary WRITE surface into the backend ❌

⚠ **The count below is the 2026-08-29 census and is now low.** A probe on 2026-12-22 found 50
distinct `action=` strings in `mrd-ad682070b7/index.html` (reads included). Side-effecting routes
added since the census include `upsert_member`, `set_member_profile` (POST), `upsert_tracked_topic`,
`set_topic_hit_status`, `set_jurisdiction_note`, `summary_queue_set`, `update_lots`,
`run_topic_search`, and `submit_manual_entry` / `rollback_manual_entry`. Re-census before relying on
the table.

`mrd-ad682070b7/index.html` carries **23 side-effecting `action=` routes** against the Apps Script
`/exec` in `indiana-agenda-tracker`. This app is *where the backend's data gets edited from* — it is
not a read-only viewer.

| Group | Routes |
|---|---|
| Tracked projects (4) | `create_tracked_project` · `update_tracked_project` · `close_tracked_project` · `delete` |
| Documents (4) | `tag_document` · `untag_document` · `tag_documents_batch` · `tag_document_upload` |
| Agenda / review (11) | `approve_agenda` · `reject_agenda` · `cancel_agenda` · `approve_summary` · `approve_reference` · `dismiss_reference` · `flag_minutes_review` · `resolve_review` · `override_meeting_type` · `update_schedule_url` · `resummarize_hearing` |
| Ops / trigger (3) | `admin_run` · `scrape_all_schedules` · `submit_issue_report` |
| **Third-party egress (1)** | `gemini_proxy` — POSTs prompt text through the backend to Google Gemini |

Three of these are true `POST`s; the rest ride `GET` query strings:

- `gemini_proxy` — `Content-Type: text/plain` is deliberate: it keeps the request a CORS *simple*
  request, because Apps Script cannot answer `OPTIONS`.
- `tag_document_upload` — **base64 file body**. This ships document bytes off the machine.
- `submit_issue_report` — form-encoded.

All of them route through `getWebAppUrl()`, which appends `?token=…` when the operator token is
present — so the gating in **Operator access** (`CLAUDE.md`) covers every write uniformly. Inert
without a token; live the moment one is entered. The four `*-ops.html` consoles hit `admin_run` the
same way.

## Outbound by relay — the `data-sales` CDN 📡

`../Sales Disclosures/arcgis/sdf_parcels_to_ago.py` pulls the `data-sales` gzip from this repo's
**public** raw CDN and republishes it into ArcGIS Online. This repo does not *produce* that data, but
it is the public distribution point a third project consumes. Anything landed on `data-sales` is
world-readable and gets re-hosted downstream.

## Retired and dead paths — do not resurrect

- ⛔ **`arcgis/sync_tracked_projects.py` is deleted** (commit `5c2e512`, 2026-08-29). It was the one
  script here that wrote outward — a one-way push into the wildhare ArcGIS Online feature layer. The
  copy here was 301 lines behind, pointed at a retired layer, and sat in a PUBLIC repo. Canonical
  copy: `../indiana-agenda-tracker/arcgis/`. Only `arcgis/README.md` remains, as a tombstone. The
  sync itself now runs **on a timer** in AGO (MIP-3, closed 2026-08-29).
- The `:8765/api/refresh-hearings` call and why `refreshHearings()` stays: see
  [`served-build.md`](served-build.md).
