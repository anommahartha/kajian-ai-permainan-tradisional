"""Gambar 1 (alur seleksi) dan Gambar 2 (sebaran per tahun) untuk naskah eSIdatek. 300 dpi, Times New Roman, label 9 pt."""
import json, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from collections import Counter
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 9})
K = json.load(open("korpus_final.json"))
fam = Counter()
for k in K:
    t = (k["title"] + " " + (k["abstract"] or "")).lower()
    f = {n for n, keys in {"ADDIE": ["addie"], "MDLC": ["mdlc", "multimedia development life cycle"], "GDLC": ["gdlc", "game development life cycle"],
         "R&D": ["research and development", "r&d"], "SDLC/XP/DSRM": ["waterfall", "sdlc", "extreme programming", "design science"]}.items() if any(x in t for x in keys)}
    for n in f: fam[n] += 1
    k["model"] = sorted(f)
n_model = sum(1 for k in K if k["model"])
print("model pengembangan per artikel:", dict(fam), "| artikel menyebut model:", n_model)
json.dump(dict(fam=dict(fam), n_model=n_model), open("stat_model.json", "w"))

# Gambar 1: alur seleksi
box = [("Rekaman dari 6 basis data (78 kueri)\nCrossref 3.900; OpenAlex 2.852;\nSemantic Scholar 2.564; Garuda 477;\nDOAJ 172; arXiv 26 (n = 9.991)", 5.3),
       ("Rekaman unik terbitan 2022 sampai 2026\nn = 5.464", 4.1),
       ("Lolos penyaringan judul\n(permainan tradisional dan istilah digital/AI)\nn = 177", 2.9),
       ("Memenuhi kriteria isi (abstrak dan teks lengkap)\nn = 53", 1.7),
       ("Artikel yang dikaji\nn = 35", 0.5)]
fig, ax = plt.subplots(figsize=(6.0, 4.4), dpi=300); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 5.9)
for i, (s, y) in enumerate(box):
    ax.add_patch(FancyBboxPatch((0.4, y - 0.45), 5.0, 0.9, boxstyle="round,pad=0.02", fc="#eef2f8", ec="#1f3f66", lw=0.8))
    ax.text(2.9, y, s, ha="center", va="center", fontsize=8.5)
    if i < len(box) - 1: ax.annotate("", (2.9, box[i + 1][1] + 0.47), (2.9, y - 0.47), arrowprops=dict(arrowstyle="->", color="#1f3f66", lw=0.8))
ex = [("Dikeluarkan: n = 4.527\n(duplikat 4.423; terbit sebelum 2022\natau tanpa tahun 104)", 4.7),
      ("Dikeluarkan: n = 5.287\n(judul tidak memuat permainan tradisional\nsekaligus istilah digital atau AI)", 3.5),
      ("Dikeluarkan: n = 124\n(tanpa artefak digital, ular tangga, lembar kerja\natau video, kajian konseptual, tanpa abstrak)", 2.3),
      ("Dikeluarkan: n = 18\n(wadah tidak terakreditasi/bereputasi 11;\nterbit sebelum 2022 3; teks lengkap\ntidak dapat diakses 4)", 1.1)]
for s, y in ex:
    ax.add_patch(FancyBboxPatch((6.0, y - 0.45), 3.85, 0.9, boxstyle="round,pad=0.02", fc="#fbeeee", ec="#c0504d", lw=0.8))
    ax.text(7.92, y, s, ha="center", va="center", fontsize=7.6)
    ax.annotate("", (6.0, y), (5.4, y), arrowprops=dict(arrowstyle="->", color="#c0504d", lw=0.8))
plt.tight_layout(pad=0.1); plt.savefig("gambar1.png"); plt.close()

# Gambar 2: sebaran per tahun
yrs = list(range(2022, 2027)); cat = [("AI", "#1f3f66"), ("AR/VR", "#4a7ab5"), ("Digital", "#b7c7dd")]
lab = {"AI": "Menerapkan AI", "AR/VR": "AR/VR tanpa AI", "Digital": "Game/aplikasi digital tanpa AI"}
c = Counter((k["year"], k["kat"]) for k in K)
fig, ax = plt.subplots(figsize=(5.6, 2.7), dpi=300); bottom = [0] * len(yrs)
for name, col in cat:
    v = [c[(y, name)] for y in yrs]
    ax.bar(yrs, v, 0.6, bottom=bottom, color=col, label=lab[name]); bottom = [b + x for b, x in zip(bottom, v)]
for y, b in zip(yrs, bottom): ax.text(y, b + 0.15, str(b), ha="center", fontsize=8.5)
ax.set_xlabel("Tahun terbit"); ax.set_ylabel("Jumlah artikel"); ax.set_ylim(0, 14); ax.set_xticks(yrs)
ax.set_xticklabels([str(y) if y < 2026 else "2026*" for y in yrs])
ax.legend(frameon=False, fontsize=8, loc="lower center", ncol=3, bbox_to_anchor=(0.5, 1.0)); ax.spines[["top", "right"]].set_visible(False)
assert sum(bottom) == 35 and c[(2026, "AI")] == 5
plt.tight_layout(pad=0.2); plt.savefig("gambar2.png"); plt.close()
print("ok")
