"""Monthly roster check: are the council and plan commission members on record still on the official site?

Free and read-only. No model, no token, no write to the backend. For each jurisdiction it reads the
official website, finds the pages that list the members, and compares them with the roster the MRD
shows (the public snapshot on this repo's `data` branch). A jurisdiction whose names are all found
needs nothing. One with a missing name is the list to press "Update Members" on, which is the billed
search and the only thing that changes the sheet.

A missing name is a lead, never a departure: sites are redesigned, and small towns list no plan commission.

    python tools/roster_check.py                       every jurisdiction with a roster
    python tools/roster_check.py lebanon westfield     only these

Writes mrd-ad682070b7/dossier/roster-check.json and .md (gitignored, served by the local server only).
The previous run is read first, so the report says what is newly missing.
"""
import concurrent.futures as cf
import datetime as dt
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse as up
import urllib.request as ur

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "mrd-ad682070b7", "dossier")
SNAPSHOT = "https://raw.githubusercontent.com/Wildhare1966/indiana-mip-tracker/data/data/bootstrap.json"
UA = "Mozilla/5.0 (compatible; roster-check/1.0)"
MAX_PAGES = 30          # per jurisdiction
PAUSE = 0.7             # seconds between requests to one site
BUDGET = 50             # seconds per jurisdiction; the report marks one that ran out
# The agenda link of these is a meeting portal on someone else's host, so it does not lead to the official site.
HOME = {
    "carmel": "https://www.carmel.in.gov/", "fishers": "https://www.fishersin.gov/",
    "westfield": "https://www.westfieldin.gov/",
}
WANT = {
    "council": re.compile(r"council|elected|officials|leadership", re.I),
    "pc": re.compile(r"plan(ning)?[\s_-]*(and zoning )?commission|boards?\b|commissions|planning|apc\b", re.I),
}
SKIP = re.compile(r"\.(pdf|docx?|xlsx?|jpe?g|png|zip|ics|mp4)(\?|$)|/calendar|/events?/|/news|login|facebook|youtube|mailto:|tel:|javascript:", re.I)
SUFFIX = {"jr", "sr", "ii", "iii", "iv"}


def get(url):
    req = ur.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    with ur.urlopen(req, timeout=10) as r:
        if "html" not in r.headers.get("Content-Type", "html"):
            return r.geturl(), ""
        return r.geturl(), r.read(3_000_000).decode(r.headers.get_content_charset() or "utf-8", "replace")


def plain(s):
    s = unicodedata.normalize("NFKD", html.unescape(s))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower().replace("'", "").replace("\u2019", "")
    return " ".join(re.sub(r"[^a-z]+", " ", s).split())


def page_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", raw)
    return plain(re.sub(r"<[^>]+>", " ", raw))


def links(base, raw):
    for m in re.finditer(r'(?is)<a\b[^>]*href=["\']([^"\'#]+)[^>]*>(.*?)</a>', raw):
        u = up.urljoin(base, html.unescape(m.group(1).strip()))
        if u.startswith("http"):
            yield u, re.sub(r"<[^>]+>", " ", m.group(2)).strip()


def name_on(name, text):
    """'full' = first and last name within three words of each other; 'last' = surname only; '' = absent."""
    parts = [p for p in plain(name).split() if p not in SUFFIX]
    if len(parts) < 2:
        return ""
    first, last, words = parts[0], parts[-1], text.split()
    seen = ""
    for i, w in enumerate(words):
        if w == last:
            seen = seen or "last"
            near = words[max(0, i - 3):i] + words[i + 1:i + 3]
            if any(x == first or (len(x) >= 3 and len(first) >= 3 and x[:3] == first[:3]) for x in near):
                return "full"
    return seen


def host(u):
    return (up.urlparse(u).hostname or "").replace("www.", "")


def check(m, prev):
    out = {"id": m["id"], "name": m["name"], "pages_read": 0, "errors": [], "bodies": {}}
    start = HOME.get(m["id"]) or m.get("agenda_landing_url") or m.get("minutes_landing_url")
    rosters = {b: [x for x in (m.get(b) or []) if (x.get("status") or "") != "departed"] for b in ("council", "pc")}
    if not start:
        out["state"] = "no official site on record"
        return out
    p = up.urlparse(start)
    home, site = f"{p.scheme}://{p.netloc}/", host(start)
    queue = [(0, u) for b in ("council", "pc") for u in [((prev.get("bodies") or {}).get(b) or {}).get("page")] if u]
    # Towns under in.gov/towns/<name>/ share a host: stay in the folder.
    folder = "/".join(start.split("/")[:5]) + "/" if site == "in.gov" else ""
    queue += [(1, folder or home), (1, start)]
    done, pages, began = set(), [], time.monotonic()
    # Stop as soon as every name on record is on one page per body.
    whole = lambda: all(any(all(name_on(x["name"], pg[1]) == "full" for x in r) for pg in pages) for r in rosters.values() if len(r) > 1)
    while queue and out["pages_read"] < MAX_PAGES and not (pages and whole()):
        if time.monotonic() - began > BUDGET:
            out["cut_short"] = True
            break
        queue.sort(key=lambda q: q[0])
        depth, u = queue.pop(0)
        u = u.split("#")[0]
        if u.rstrip("/") in done:
            continue
        done.add(u.rstrip("/"))
        try:
            final, raw = get(u)
        except Exception as e:
            out["errors"].append(f"{u}: {getattr(e, 'code', '') or type(e).__name__}")
            time.sleep(PAUSE)
            continue
        out["pages_read"] += 1
        if host(final) != site and u in (home, start):
            site = host(final)          # the town moved to a new address
        pages.append((final, page_text(raw)))
        if depth < 4:
            for v, label in links(final, raw):
                if host(v) != site or SKIP.search(v) or (folder and not v.startswith(folder)):
                    continue
                key = up.unquote(up.urlparse(v).path) + " " + label
                hit = [b for b in WANT if WANT[b].search(key)]
                if hit:
                    direct = re.search(r"council|commission", key, re.I)
                    queue.append((depth + (1 if direct else 2), v))
        time.sleep(PAUSE)
    for b, roster in rosters.items():
        if not roster:
            continue
        best = max(pages, key=lambda pg: sum(name_on(x["name"], pg[1]) == "full" for x in roster), default=None)
        score = sum(name_on(x["name"], best[1]) == "full" for x in roster) if best else 0
        agenda = bool(best) and re.search(r"agendacenter|viewfile|agenda|minutes", best[0], re.I)
        # Under half the names is some other page, and an agenda proves who attended, never who left.
        if score < max(2, len(roster) / 2) or (agenda and score < len(roster)):
            out["bodies"][b] = {"state": "no member list found", "on_record": len(roster)}
            continue
        missing, partial = [], []
        for x in roster:
            r = name_on(x["name"], best[1])
            if r == "last":
                partial.append(x["name"])
            elif not r:
                missing.append(x["name"])
        was = ((prev.get("bodies") or {}).get(b) or {}).get("missing") or []
        out["bodies"][b] = {"state": "all found" if not missing and not partial else "look", "on_record": len(roster), "found": score,
                            "page": best[0], "missing": missing, "surname_only": partial, "newly_missing": [n for n in missing if n not in was]}
    states = [v["state"] for v in out["bodies"].values()]
    out["state"] = ("site did not answer" if not out["pages_read"] else "look" if "look" in states
                    else "all found" if states and set(states) == {"all found"} else "partly checked" if "all found" in states else "no member list found")
    return out


def main():
    want = set(sys.argv[1:])
    snap = json.loads(ur.urlopen(ur.Request(SNAPSHOT, headers={"User-Agent": UA}), timeout=60).read())
    munis = [m for m in snap["municipalities"] if (m.get("council") or m.get("pc")) and (not want or m["id"] in want)]
    if not munis:
        sys.exit("no jurisdiction with a roster matches: " + ", ".join(sorted(want)))
    path = os.path.join(OUT, "roster-check.json")
    try:
        old = {j["id"]: j for j in json.load(open(path, encoding="utf-8"))["jurisdictions"]}
    except (OSError, ValueError, KeyError):
        old = {}
    # One thread per jurisdiction: each is its own site and paces itself, so no site sees more than one reader.
    with cf.ThreadPoolExecutor(len(munis)) as ex:
        res = list(ex.map(lambda m: check(m, old.get(m["id"], {})), munis))
    merged = {**old, **{r["id"]: r for r in res}}
    os.makedirs(OUT, exist_ok=True)
    today = dt.date.today().isoformat()
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"checked": today, "jurisdictions": list(merged.values())}, f, indent=1, ensure_ascii=False)
    order = ["look", "partly checked", "no member list found", "site did not answer", "no official site on record", "all found"]
    lines = [f"# Roster check, {today}", "", "A missing name is a lead, not a departure. Open the page, then press Update Members for that jurisdiction in the MRD.", ""]
    for st in order:
        group = [r for r in res if r["state"] == st]
        if not group:
            continue
        lines += [f"## {st} ({len(group)})", ""]
        for r in group:
            lines.append(f"- **{r['name']}** ({r['pages_read']} pages read{', ran out of time' if r.get('cut_short') else ''})")
            for b, v in r["bodies"].items():
                t = f"  - {b}: {v['state']}, " + (f"{v['found']} of {v['on_record']} found, {v['page']}" if "page" in v else f"{v['on_record']} on record")
                for k, lab in (("missing", "not on the page"), ("surname_only", "surname only"), ("newly_missing", "new since last run")):
                    if v.get(k):
                        t += f"; {lab}: {', '.join(v[k])}"
                lines.append(t)
        lines.append("")
    with open(os.path.join(OUT, "roster-check.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
