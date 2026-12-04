# Dataset Mindly

Status: belum dibuat. Tidak ada data responden nyata atau hasil eksperimen.
Owner: Annisa Apriliyanty Balqis.

Sumber: Panduan Kelompok 2 §7, salinan teks `docs/references/group-guide.txt`.
Rencana: 800 baris sintetis, NumPy default_rng(2), 8 fitur dalam kontrak bersama;
ID UUID acak independen generator numerik; gender L/P hanya audit; target tiga kelas.
Pertahankan urutan pengambilan bilangan acak, clipping, rounding, koefisien, noise dan
ambang label persis PDF. Jangan mengganti formula demi skor lebih tinggi.
Distribusi acuan dosen (bukan hasil proyek): .419/.389/.192.

TODO DE-01/02/03: generator, validasi, EDA; isi jumlah/distribusi aktual, checksum CSV,
versi NumPy, seed, kamus data, grafik dan perintah reproduksi setelah dijalankan.
Split stratified 80/20 seed42; CV5 pada latih; gender/id dikeluarkan dari fitur.
`datasets/raw/` dan `datasets/processed/` diabaikan Git kecuali placeholder agar data nyata tidak terunggah.
Data sintetis tidak membuktikan validitas klinis atau fairness pada populasi nyata.

Navigasi: generate.py untuk generator/validasi, preprocess.py untuk split, analyze.py
untuk EDA, datasets/raw dan datasets/processed untuk data. Kamus data ada di bawah. knowledge_base/ hanya sumber
publik yang ditinjau manusia bagi ekstensi RAG opsional; tidak mencampur data mahasiswa.

Kuesioner nyata opsional: minimal 60 responden tambahan, consent eksplisit dan
proses tata kelola disetujui; tidak mencampur data nyata tanpa dokumentasi sumber.


# Kamus data

Urutan kanonis: `shared/features.py`; label di `shared/features.py`, validasi di
`shared/schemas.py`. Rentang sintetis bukan ambang medis.
Jawaban input bisa sensitif ketika dikaitkan individu; aplikasi tidak menyimpan jawaban.

| Kolom | Tipe / satuan | Rentang / contoh | Penggunaan / privasi |
|---|---|---|---|
| semester | integer / semester | 1–8 / 4 | Fitur; akademik |
| beban_sks | integer / SKS | 12–24 / 22 | Fitur; akademik |
| jam_tidur | float / jam per hari | 3–10 / 5.0 | Fitur; gaya hidup |
| jam_kerja | integer / jam per minggu | 0–24 / 8 | Fitur; aktivitas |
| jam_layar | float / jam per hari | 1–16 / 9.0 | Fitur; gaya hidup |
| olahraga_per_minggu | integer / hari per minggu | 0–5 / 2 | Fitur; gaya hidup |
| dukungan_sosial | integer / skala persepsi | 1–5 / 3 | Fitur; sosial |
| ipk | float / poin | 1.5–4.0 / 3.4 | Fitur; akademik |
| id_responden | teks UUID acak | contoh dibuat generator | Offline, bukan fitur; pseudonim |
| jenis_kelamin | kategori | L/P | Offline audit fairness saja; bukan input aplikasi |
| risiko_stres | kategori | rendah/sedang/tinggi | Target sintetis; bukan diagnosis |
| consent | boolean | true | Wajib request; tidak disimpan pada log minimal |
| respondent_id | teks UUID acak | dibuat server | Audit dan antrean; tanpa pemetaan identitas |
| created_at | teks waktu UTC | ISO8601 | Audit minimal |
| category | kategori | rendah/sedang/tinggi | Audit minimal |
| high_probability | float | 0–1 | Hanya antrean terbatas konselor |

Rencana consent nyata memerlukan bukti, versi dan retensi terpisah; lihat ethics.md.
