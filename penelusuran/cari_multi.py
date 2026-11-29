"""Penelusuran multi-basis data 2022-2026: Crossref, OpenAlex, DOAJ, Garuda, Semantic Scholar, arXiv.
Pakai: python3 cari_multi.py <db>  -> hasil_<db>.json"""
import html, json, re, sys, time, urllib.parse as up, urllib.request as ur
DB = sys.argv[1]; Q = [l.strip() for l in open("query_all.txt") if l.strip()]
UA = {"User-Agent": "research-script/1.0"}
def get(url, ua=UA, raw=False, tries=5):
    for i in range(tries):
        try:
            r = ur.urlopen(ur.Request(url, headers=ua), timeout=40).read().decode("utf-8", "ignore")
            return r if raw else json.loads(r)
        except Exception as e:
            print("  ulang", i, e, file=sys.stderr); time.sleep(4 * (i + 1))
    return None
def rec(q, doi, title, year, venue, abstract="", typ=""):
    doi = (doi or "").lower().replace("https://doi.org/", "").strip() or None
    return dict(db=DB, q=q, doi=doi, title=re.sub(r"\s+", " ", html.unescape(title or "")).strip(), year=year,
                venue=re.sub(r"\s+", " ", venue or "").strip(), abstract=re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", abstract or "")).strip(), type=typ)
out, log = [], []
for q in Q:
    n = 0
    if DB == "crossref":
        d = get("https://api.crossref.org/works?rows=50&filter=from-pub-date:2022-01-01,until-pub-date:2026-12-31,type:journal-article,type:proceedings-article"
                "&select=DOI,title,issued,container-title,abstract,type&query.bibliographic=" + up.quote(q))
        for w in (d or {}).get("message", {}).get("items", []):
            out.append(rec(q, w["DOI"], (w.get("title") or [""])[0], (w.get("issued", {}).get("date-parts") or [[None]])[0][0],
                           (w.get("container-title") or [""])[0], w.get("abstract"), w.get("type"))); n += 1
        tot = (d or {}).get("message", {}).get("total-results")
    elif DB == "openalex":
        d = get("https://api.openalex.org/works?per-page=50&filter=from_publication_date:2022-01-01,to_publication_date:2026-12-31,type:article|preprint&search=" + up.quote(q)
                + "&select=doi,title,publication_year,primary_location,abstract_inverted_index,type")
        for w in (d or {}).get("results", []):
            inv = w.get("abstract_inverted_index") or {}
            ab = " ".join(t for t, _ in sorted(((t, p) for t, ps in inv.items() for p in ps), key=lambda x: x[1]))
            out.append(rec(q, w.get("doi"), w.get("title"), w.get("publication_year"),
                           ((w.get("primary_location") or {}).get("source") or {}).get("display_name"), ab, w.get("type"))); n += 1
        tot = (d or {}).get("meta", {}).get("count")
    elif DB == "doaj":
        d = get("https://doaj.org/api/search/articles/" + up.quote(f"{q} AND bibjson.year:[2022 TO 2026]") + "?pageSize=100")
        for r in (d or {}).get("results", []):
            b = r["bibjson"]; doi = next((i["id"] for i in b.get("identifier", []) if i.get("type", "").lower() == "doi"), None)
            out.append(rec(q, doi, b.get("title"), int(b["year"]) if str(b.get("year", "")).isdigit() else None,
                           b.get("journal", {}).get("title"), b.get("abstract"), "journal-article")); n += 1
        tot = (d or {}).get("total")
    elif DB == "garuda":
        tot = None
        for p in range(1, 6):
            h = get(f"https://garuda.kemdiktisaintek.go.id/documents?page={p}&q=" + up.quote(q), ua={"User-Agent": "Mozilla/5.0"}, raw=True)
            if not h: break
            if tot is None: tot = (re.findall(r"Found (\d+) documents", h) or [None])[0]
            items = h.split('<div class="article-item">')[1:]
            for it in items:
                t = re.search(r'class="title-article"[^>]*>\s*<xmp>(.*?)</xmp>', it, re.S)
                sub = re.search(r'<xmp class="subtitle-article">(.*?)</xmp>', it, re.S)
                y = re.findall(r"\((\d{4})\)", sub.group(1) if sub else "")
                doi = re.search(r'DOI:\s*(10\.[^\s<]+)', it); ab = re.search(r'<xmp class="abstract-article">(.*?)</xmp>', it, re.S)
                ven = re.sub(r"\s*Vol.*", "", sub.group(1)).strip() if sub else ""
                out.append(rec(q, doi.group(1) if doi else None, t.group(1) if t else "", int(y[0]) if y else None, ven, ab.group(1) if ab else "", "journal-article")); n += 1
            if len(items) < 10: break
            time.sleep(1)
    elif DB == "s2":
        d = get("https://api.semanticscholar.org/graph/v1/paper/search/bulk?year=2022-2026&fields=title,year,externalIds,venue,abstract,publicationTypes&query=" + up.quote(q), tries=8)
        for w in (d or {}).get("data", []):
            out.append(rec(q, (w.get("externalIds") or {}).get("DOI"), w.get("title"), w.get("year"), w.get("venue"), w.get("abstract"), ",".join(w.get("publicationTypes") or []))); n += 1
        tot = (d or {}).get("total"); time.sleep(3)
    elif DB == "arxiv":
        h = get("https://export.arxiv.org/api/query?max_results=50&search_query=" + up.quote("all:" + " AND all:".join(q.split())), raw=True)
        for e in (h or "").split("<entry>")[1:]:
            y = int(re.search(r"<published>(\d{4})", e).group(1))
            if y < 2022: continue
            doi = re.search(r"<arxiv:doi[^>]*>([^<]+)", e)
            out.append(rec(q, doi.group(1) if doi else None, re.search(r"<title>(.*?)</title>", e, re.S).group(1), y, "arXiv",
                           re.search(r"<summary>(.*?)</summary>", e, re.S).group(1), "preprint")); n += 1
        tot = None; time.sleep(3)
    log.append((q, tot, n)); print(DB, q, tot, n, file=sys.stderr, flush=True); time.sleep(1)
json.dump(out, open(f"hasil_{DB}.json", "w"), ensure_ascii=False, indent=1)
json.dump(log, open(f"log_{DB}.json", "w"), ensure_ascii=False, indent=1)
print(DB, "rekaman:", len(out))
