# Kajian AI pada Game Berbasis Permainan Tradisional Indonesia

Data dan skrip pendukung untuk artikel kajian pustaka *Tren dan Tantangan Penerapan Kecerdasan Buatan pada Game
Berbasis Permainan Tradisional Indonesia*.

## Materi pendukung

[`materi_pendukung/Materi_Pendukung_Kueri_Penelusuran.pdf`](materi_pendukung/Materi_Pendukung_Kueri_Penelusuran.pdf) (juga tersedia dalam format .docx):

- **Tabel S1.** Daftar 78 kueri penelusuran dan jumlah rekaman per basis data, beserta filter dan batas hasil tiap API.
- **Tabel S2.** Penilaian mutu bukti 35 studi: validasi ahli (beserta validatornya), kelompok kontrol, effect size, izin/etika, dan baseline untuk studi AI.

## Isi

| Folder | Berkas | Keterangan |
|---|---|---|
| `penelusuran/` | `query_all.txt` | 78 kueri penelusuran (bahasa Indonesia dan Inggris) |
| | `cari_multi.py` | Penelusuran otomatis lewat API publik Crossref, OpenAlex, Semantic Scholar (bulk search), DOAJ, arXiv, dan halaman pencarian Garuda |
| | `log_<basisdata>.json` | Jumlah total hasil dan jumlah rekaman yang diambil per kueri |
| | `lampiran_kueri.csv` | Tabel S1: rekaman per kueri per basis data (total 9.991) |
| | `saring.py` | Penggabungan duplikat (DOI, lalu judul ternormalkan), batas 2022–2026, dan penyaringan judul |
| `korpus/` | `korpus_final.py`, `korpus_final.json` | Klasifikasi 35 artikel akhir (permainan, kategori teknologi, teknik, evaluasi) dari teks lengkap |
| | `penilaian_mutu.csv` | Tabel S2: penilaian mutu bukti 35 studi (validasi ahli, kelompok kontrol, effect size, izin/etika, baseline AI) |
| | `eval_full.json`, `stat_teks.json` | Hitungan platform, model pengembangan, dan cara evaluasi dari teks lengkap |
| `gambar/` | `gambar.py`, `gambar1.png`, `gambar2.png` | Gambar 1 (alur seleksi) dan Gambar 2 (sebaran per tahun) |

## Menjalankan ulang

Python 3.9+ tanpa pustaka tambahan untuk penelusuran; `matplotlib` untuk gambar.

```bash
cd penelusuran
for db in crossref openalex doaj garuda s2 arxiv; do python3 cari_multi.py $db; done   # hasil_<db>.json
python3 saring.py                                                                    # gabung.json, lolos_judul.json
cd ../korpus && python3 korpus_final.py
cd ../gambar && cp ../korpus/korpus_final.json . && python3 gambar.py
```

Hasil penelusuran ulang dapat berbeda karena indeks basis data terus diperbarui. Penelusuran asli dijalankan pada
28 dan 29 November 2026; 15 kueri OpenAlex tidak terjalankan karena batas kuota harian.

## Yang tidak disertakan

- PDF artikel dan abstrak hasil penelusuran (`hasil_*.json`, `gabung.json`), karena hak cipta milik penulis dan penerbit.
- Naskah artikel.
