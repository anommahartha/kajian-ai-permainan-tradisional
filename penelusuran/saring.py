"""Gabung hasil semua basis data, dedup (DOI lalu judul ternormalisasi), batas 2022-2026, saring judul."""
import json, re, glob, unicodedata
from collections import Counter, defaultdict
R = [r for f in sorted(glob.glob("hasil_*.json")) for r in json.load(open(f))]
per_db = Counter(r["db"] for r in R)
def nt(t): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", (t or "").lower()))[:120]
G, by_doi, by_t = [], {}, {}
for r in R:
    k = by_doi.get(r["doi"]) if r["doi"] else None
    if k is None: k = by_t.get(nt(r["title"]))
    if k is None:
        k = len(G); G.append(dict(r, dbs={r["db"]}))
    else:
        g = G[k]; g["dbs"].add(r["db"])
        for f in ("doi", "abstract", "venue", "year"):
            if not g.get(f) and r.get(f): g[f] = r[f]
        if len(r.get("abstract") or "") > len(g.get("abstract") or ""): g["abstract"] = r["abstract"]
    if G[k]["doi"]: by_doi[G[k]["doi"]] = k
    by_t[nt(r["title"])] = k
yr = [g for g in G if g["year"] and 2022 <= g["year"] <= 2026]
trad = re.compile(r"permainan (tradisional|rakyat)|traditional (board |folk )?games?|folk games?|congklak|dakon|dhakon|dakonan|mancala|gobak|galasin|engklek|sondah|setatak|egrang|tajog|macanan|bentengan|petak umpet|kelereng|gundu|gasing|gangsing|lato|ular tangga|sepak takraw|balap karung|hompimpa|pacu jalur|bagapit|boy-?boyan|dam-?daman|lompat tali|cublak|bekel|galah", re.I)
dig = re.compile(r"\bgames?\b|\bgim\b|aplikasi|android|augmented|virtual|algoritma|algorithm|kecerdasan buatan|artificial|computer vision|machine learning|deep learning|unity|minimax|alpha|fuzzy|finite state|monte carlo|\bnpc\b|\bai\b|yolo|digital|multimedia|simulasi|simulation", re.I)
ex = re.compile(r"anak usia|usia dini|motorik|kinestetik|kebugaran|paud|\btk\b|raudhatul|raudlatul|siswa sd|sekolah dasar|karakter siswa|tunagrahita|literature study|etnomatematika|ethnomathematics|penjas|pendidikan jasmani|physical education|olahraga|kebugaran", re.I)
kuat = re.compile(r"android|augmented|\bAR\b|virtual reality|\bVR\b|algoritma|algorithm|artificial|kecerdasan buatan|machine learning|deep learning|unity|minimax|alpha|fuzzy|finite state|monte carlo|\bnpc\b|yolo|computer vision|aplikasi|application|digital|game edukasi|educational game|edugame|video game|mobile|berbasis web|web-based|multimedia|gamifi|\b[23]d\b|rancang bangun|perancangan game|pengembangan game|game development|\bgim\b|game design|desain game|interaktif|interactive|\bapps?\b|online|multiplayer", re.I)
keep = [g for g in yr if trad.search(g["title"]) and kuat.search(g["title"]) and (not ex.search(g["title"]) or re.search(r"android|augmented|virtual|algoritma|algorithm|artificial|kecerdasan|aplikasi|game edukasi|educational game|unity|digital", g["title"], re.I))]
for g in G: g["dbs"] = sorted(g["dbs"])
print("rekaman mentah per db:", dict(per_db), "| total", len(R))
print("unik setelah dedup:", len(G), "| 2022-2026:", len(yr), "| lolos judul:", len(keep))
print("lolos judul per sumber (sumber pertama yang memuat):", Counter(d for g in keep for d in g["dbs"]))
json.dump(G, open("gabung.json", "w"), ensure_ascii=False, indent=1)
json.dump(keep, open("lolos_judul.json", "w"), ensure_ascii=False, indent=1)
