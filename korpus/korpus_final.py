"""Korpus akhir kajian (2022-2026, enam basis data, jurnal/prosiding tervalidasi): klasifikasi manual dari judul, abstrak, dan teks lengkap."""
import json
# doi: (permainan, kategori teknologi, teknik, evaluasi, tingkat bukti)
C = {
 "10.37859/coscitech.v3i3.4399": ("Beragam (Nusantara)", "Digital", "Aplikasi informasi", "Black box", "teks lengkap"),
 "10.26905/jasiek.v5i2.11325": ("Beragam", "AR/VR", "AR marker", "Black box", "teks lengkap"),
 "10.33394/jk.v9i4.9492": ("Gobak sodor", "Digital", "Multiplayer online 3D", "Validasi ahli media 83,93%", "teks lengkap"),
 "10.47111/jti.v17i1.6710": ("Bagapit", "AI", "Alpha-Beta Pruning, MTD(f)", "Black box", "teks lengkap"),
 "10.30656/gauss.v6i1.6489": ("Engklek", "AR/VR", "AR hologram", "Angket dan observasi, 29 siswa", "teks lengkap"),
 "10.70309/ticom.v13i1.142": ("Congklak", "AI", "Alpha-Beta Pruning", "Black box, kuesioner kegunaan 81,9%", "teks lengkap"),
 "10.30998/jd.v12i3.23444": ("Egrang (tajog)", "Digital", "Game 3D", "Black box", "teks lengkap"),
 "10.37058/sport.v9i1.14345": ("Beragam (motorik kasar)", "Digital", "Aplikasi multibahasa", "Validasi ahli media 76,55% dan materi 82,76%; uji coba 30 mahasiswa", "teks lengkap"),
 "10.36040/jati.v9i3.13695": ("Timbek juluk, bebetisan, ma'bekel", "Digital", "Puzzle 2D", "Black box; alpha dan beta testing dengan kuesioner", "teks lengkap"),
 "10.29210/1141800": ("Permainan tradisional Bali", "AR/VR", "AR", "Eksperimen pretest-posttest, 60 siswa", "teks lengkap"),
 "10.23917/jramathedu.v10i1.4298": ("Engklek", "AR/VR", "AR hologram", "Validasi ahli, uji kelayakan 29 siswa", "teks lengkap"),
 "10.36040/jati.v10i5.19393": ("Congklak", "Digital", "Visual novel, branching narrative", "GUESS-18, 26 responden", "teks lengkap"),
 "10.31004/obsesi.v10i4.8665": ("Congklak", "AR/VR", "AR", "Kualitatif, 15 anak", "teks lengkap"),
 "10.36596/jitu.v10i1.2184": ("Gobak sodor", "AI", "YOLOv8, ResNet50 (re-identification)", "CMC Rank-1 dan Rank-5 100%, mAP 1,00", "teks lengkap"),
 "10.34148/teknika.v15i3.1562": ("Congklak", "AI", "AlphaZero, MCTS, AlphaDDA", "Elo 1729,31; uji pemain 10 orang", "teks lengkap"),
 "10.1515/pdtc-2026-0009": ("Dakon", "AI", "MediaPipe, SVM, LLM (Gemini 3 Flash)", "Presisi 1,00, recall 0,72-0,77; 20 pengguna", "teks lengkap"),
 "10.32877/bt.v8i3.3748": ("Dakon", "AI", "Lawan berbasis aturan", "Black box, Likert 20 siswa", "teks lengkap"),
 "10.32877/bt.v9i1.4010": ("Bentengan", "Digital", "Multiplayer online (Photon)", "SUS 63,33; 15 siswa", "teks lengkap"),
 "10.55606/juitik.v6i2.2309": ("Beragam (mini-game)", "Digital", "Multiplayer lokal, level kesulitan", "Alpha testing", "teks lengkap"),
 "10.46838/jbic.v7i2.1410": ("Engklek", "Digital", "Game web", "Baru tahap analisis dan desain", "teks lengkap"),
 # tambahan dari OpenAlex, Semantic Scholar, Garuda, DOAJ
 "10.56707/ijoerar.v4i2.169": ("Engklek", "Digital", "Media engklek digital interaktif (etnosains)", "Kuasi-eksperimen 64 siswa, N-Gain 0,72 vs 0,49", "teks lengkap"),
 "10.11591/ijere.v14i4.32206": ("Lato-lato", "AR/VR", "VR-STEAM, model waterfall", "Validasi ahli, PLS-SEM 60 mahasiswa", "teks lengkap"),
 "10.3991/ijim.v16i06.27855": ("Bola boy", "Digital", "Media Android pembelajaran fisika", "Validasi ahli 3,80-4,40; keterbacaan 30 siswa", "teks lengkap"),
 "10.33394/jk.v11i2.15657": ("Dakon", "Digital", "Game Android Smartda", "Validasi 3 ahli; 111 anak dan 7 guru", "teks lengkap"),
 "10.32520/stmsi.v13i1.3770": ("Adu biji para, statak, gasing, congklak", "Digital", "Game Android (GDLC)", "Alpha dan beta testing dengan kuesioner", "teks lengkap"),
 "10.35508/jicon.v11i1.9012": ("Balap karung", "Digital", "Game 3D Android, desain antarmuka", "SUS 69,42", "teks lengkap"),
 "10.23887/ijerr.v5i2.48802": ("Permainan tradisional Bali", "Digital", "Multimedia interaktif Android (ADDIE)", "Validitas 95,79%; uji t pretest-posttest", "teks lengkap"),
 "bite2025": ("Madende dan maguli (Luwu)", "AR/VR", "AR image tracking (Unity)", "Validitas 85%; 25 siswa, N-gain 0,48", "teks lengkap"),
 "10.36706/jipf.v10i1.19338": ("Gasing", "Digital", "Aplikasi etnofisika Android", "Validasi 83,8%; respons siswa 87%", "teks lengkap"),
 "10.30736/je-unisla.v8i2.1138": ("Beragam", "AR/VR", "AR Android (DGBL)", "Validasi ahli dan observasi", "teks lengkap"),
 "didaktik2025": ("Beragam", "AR/VR", "Media AR (ADDIE)", "Validasi ahli 94-96%; 20 siswa", "teks lengkap"),
 "10.30605/cjpe.8.2.2025.6013": ("Engklek", "Digital", "Kuis digital engklek (ADDIE)", "Validasi 95,5%; 14 anak", "teks lengkap"),
 "10.61769/telematika.v17i2.524": ("Beragam (pemetaan)", "Digital", "SIG berbasis web (RAD)", "Black box, UEQ di atas 2", "teks lengkap"),
 "10.36456/eab74t67": ("Bagapit", "AI", "Random Forest Regressor, Negamax, Alpha-Beta Pruning", "R2 0,9134; menang 84,2% melawan agen berbasis aturan", "teks lengkap"),
 "10.17509/jsl.v6i4.57961": ("Egrang", "Digital", "Mobile learning terintegrasi egrang", "Kuasi-eksperimen 64 siswa, N-gain 0,20 vs 0,09", "teks lengkap"),
}
# Metadata (judul, tahun, wadah) diambil dari gabung.json, keluaran penelusuran/saring.py.
G = json.load(open("../penelusuran/gabung.json"))
K = {g["doi"]: g for g in G if g["doi"]}
X = {"bite2025": "Media Augmented Reality Berbasis Permainan Tradisional untukMeningkatkan Literasi Numerasi Siswa",
     "didaktik2025": "Pengembangan Media Augmented Reality Permainan Tradisional Di Sekolah Dasar Negeri 060856 Medan"}
T = {g["title"]: g for g in G}
for k, t in X.items(): K[k] = dict(T[t], doi=k)
keep = ("doi", "title", "year", "venue")
out = [dict({f: K[d].get(f) for f in keep}, game=g, kat=c, teknik=t, evaluasi=e, bukti=b) for d, (g, c, t, e, b) in C.items()]
assert len(out) == 35 and all(2022 <= k["year"] <= 2026 for k in out), [k["year"] for k in out]
json.dump(out, open("korpus_final.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
yr = Counter((k["year"], k["kat"]) for k in out); kat = Counter(k["kat"] for k in out)
print("per kategori:", dict(kat), "| AI %:", round(100 * kat["AI"] / len(out), 1))
for y in range(2022, 2027): print(y, {c: yr[(y, c)] for c in ["AI", "AR/VR", "Digital"]}, "total", sum(yr[(y, c)] for c in ["AI", "AR/VR", "Digital"]))
print("bukti:", Counter(k["bukti"] for k in out))
ai = [k for k in out if k["kat"] == "AI"]; print("AI per tahun:", Counter(k["year"] for k in ai))
print("AI <=2024:", sum(k["year"] <= 2024 for k in ai), "| 2025-2026:", sum(k["year"] >= 2025 for k in ai))
