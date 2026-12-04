# L1 Project Charter — template untuk ditinjau tim

Produk: **Mindly — Better Mind, Better Life.**
Repository: https://github.com/manndev-af/tugas-akhir-ai-k2. Kelompok 2, Artificial Intelligence,
S1 Informatika, Fakultas Teknik, Universitas Negeri Padang.
Topik jalur A: Klasifikasi Tingkat Risiko Stres Mahasiswa, multiclass classification.

Pengguna: konselor kampus berwenang. Masalah: waktu terbatas untuk memprioritaskan
tawaran konseling berdasarkan kuesioner. Sistem pendidikan, bukan diagnosis.

Rumusan masalah yang diusulkan:
1. Berapa macro F1 dan recall tinggi dibandingkan DummyClassifier?
2. Faktor kuesioner apa berkaitan dengan hasil dan kesalahan kelas tinggi?
3. Apakah recall tinggi berbeda antara kelompok L/P, dengan ukuran sampel dijelaskan?

Data rencana: 800 respons sintetis formula dosen, delapan fitur; tambahan nyata opsional
>=60 dengan persetujuan. Metrik: macro F1 >=.65 (aspirasi .75), recall tinggi target
>=.80 (aspirasi .85), high-as-low target 0. Target bukan jaminan hasil.
Manfaat: antrean pseudonim memudahkan tinjauan konselor; tidak menolak layanan berdasarkan skor.
Risiko: bias data sintetis, stigma, kebocoran data. Mitigasi: disclosure, audit, akses terbatas.

| Anggota | Peran |
|---|---|
| Muhammad Salman Alfarisi | Project Manager & Tech Lead |
| Annisa Apriliyanty Balqis | Data Engineer |
| Firdaus Saputra | Model Engineer |
| Fajar Rizky Kurniawan | App & Integration Engineer |
| Najla Mutiara Thamrin | QA & Ethics Officer |

Validasi kebutuhan konselor (wawancara/simulasi): TODO, cantumkan metode dan bukti.
Persetujuan CP1: TODO, tidak diasumsikan. Tautan LMS/repository: TODO.
Deadline L6 12 Desember 2026 23.59 WIB; presentasi 14 Desember 2026.


---

# Register risiko

| Risiko | Dampak / peluang awal | Mitigasi | Pemilik / trigger |
|---|---|---|---|
| Sintetis dianggap klinis | Tinggi / sedang | Disclaimer tiap hasil, label dataset, tanpa klaim validasi klinis | Najla / semua komunikasi |
| Target recall tidak tercapai | Tinggi / sedang | CV latih, class weights/tuning/threshold, analisis jujur tanpa memanipulasi test | Firdaus / recall CV rendah |
| Kebocoran identitas atau probabilitas | Tinggi / sedang | Minimisasi, role, no-store, OS access, audit log, consent | Fajar+Najla / perubahan DB/data nyata |
| Overfitting atau leakage | Tinggi / sedang | Test disegel, scaler Pipeline, seleksi hanya CV, catat keputusan | Firdaus / perubahan eksperimen |
| Model/dependensi/demo gagal | Sedang / sedang | Pin teruji, 503 aman, smoke, video cadangan dan laptop rehearsal | Fajar / CP3 |
| Integrasi antar anggota terlambat | Tinggi / sedang | Kontrak bersama, kartu<=1hari, PR kecil, CI, dependency review | Salman / task terblokir |
| Consent/retensi belum jelas | Tinggi / sedang | Sintetis saja sampai tata kelola disetujui | Najla / rencana data nyata |

Update probabilitas, bukti, tindakan dan tanggal saat rapat; jangan klaim risiko sudah terselesaikan.


---

# Hasil implementasi starter

Catatan historis bootstrap sebelum refactor. Struktur/hasil verifikasi terkini:
[refactor report](ARCHITECTURE.md). Status42 tes di bawah adalah baseline lama.

Lingkup: fondasi sesuai writing-block.md pada workspace tugas-akhir yang semula kosong.
Git induk memiliki tugas lain; tidak dipindahkan, dihapus, ditambahkan ke staging atau di-commit.
Tidak membuat remote, push, undangan, tagv1.0, atau persetujuan fiktif.

Arsitektur: modular monolith Application/API/Model/Data. Python3.12.13, Flask factory,
Blueprints, Jinja2, CSS biasa disajikan langsung, JavaScript native, SQLite, sklearn.
Delapan fitur/urutan terpusat, API validasi+consent+CSRF, antrean konselor terautentikasi,
log minimal terpisah probabilitas, konfigurasi environment, artefak gagal503.
Model factory dan split/CV tersedia; pelatihan/eksperimen tetap tugas Firdaus.

Struktur lengkap dan inventaris file dibuat: [directory-tree.txt](directory-tree.txt).
Semua file proyek merupakan file baru pada bootstrap. Lockfile npm dan node_modules
dari bootstrap kini dihapus; app/static/css/global.css dan CSS halaman disunting langsung.
requirements berasal versi yang benar dipasang, bukan versi dugaan.
Paket virtualenv, secret dan SQLite lokal tidak termasuk file publik.
requirements runtime mencakup pin transitif; requirements-dev menambahkan Pytest/Ruff.

Kontrak: [API](API.md), [model](API.md),
[kamus](../data/README.md), [traceability](PROJECT.md).
README memuat setup Windows/Linux dan perintah uji. Smoke memakai DB temporer.
Setup nyata juga dijalankan, tanpa mengisi kredensial atau kontak konselor rekaan.

Verifikasi aktual: 42 tes lulus; Ruff check/format, smoke dan buildCSS lulus;
versi terkunci terpasang ulang tanpa perubahan. Detail: reports/testing/starter-checks.md.
GitHub Actions disiapkan, belum dieksekusi remote. Linux belum dijalankan lokal.
Browser MCP gagal membuat folder profil dengan EPERM; E2E belum diklaim lulus.

Batas dan pekerjaan tersisa:
- Annisa: DE-01/02/03 generator formula dosen, validator, EDA dan dokumentasi aktual.
- Firdaus: ME-01–07 training, CV, dua perbaikan, threshold OOF, final sekali,
  analisis faktor/error, ekspor model+metadata. Belum ada skor atau artefak model.
- Fajar: AE-01–04 uji/revisi UI, integrasi model nyata, kontak resmi, auth hardening,
  retensi/penghapusan dan alur kontak sukarela jika disetujui.
- Najla: QA-01–03 fairness L/P+n, k-anonymity, kajian UU PDP, model card, enam
  skenario model final, browser/mobile dan laporan bukti.
- Salman: konfirmasi ADR-01/02/03, review kontrak/PR, papan tim dan paket rilis.
  Kelima anggota melengkapi logbook, kontribusi, laporan, slide dan video masing-masing.

Konfirmasi dosen belum diterima: matriks awal OOF, log/antrean terpisah dan target recall.
Data nyata belum diizinkan oleh tata kelola proyek. Tidak ada klaim kepatuhan hukum
atau validasi klinis. Login belum diberi throttle produksi; demo sintetis lokal saja.
Antrean pseudonim tidak dapat menghubungi mahasiswa karena tidak ada pemetaan identitas.

Rekomendasi commit pertama: `chore: initialize Mindly starter kit and shared contracts`.


---

# Jadwal dan paket akademik

Tanggal acuan bukan bukti penyerahan:

| Luaran | Jadwal WIB | Isi / status |
|---|---|---|
| L1 | 1 Des 23.59, CP1 2 Des | Project Charter; template tersedia, persetujuan TODO |
| L2/L3 | 3 Des 23.59 | Desain2–3 halaman, repo, Kanban dan logbook; template, tautan TODO |
| L4 | 6 Des 23.59, CP2 7 Des | Progres1 halaman, CV dan CM awal; belum eksperimen |
| L5 | 10 Des 23.59, CP3 10 Des | Progres2 halaman, demo, perbaikan dan etika; TODO |
| L6 | 12 Des 2026 23.59 | LaporanPDF, repo runnable, slide, video, tagv1.0; TODO |
| L7 | 14 Des 23.59 | Refleksi individu<=1halaman dan peer assessment LMS; TODO |

Presentasi 14 Desember: 10 menit + tanya jawab5 menit; semua anggota bicara.
Latihan 13 Desember dengan stopwatch dan video cadangan.

Rencana slide8–12 halaman (usulan10): judul/tim, masalah, data/consent, arsitektur,
baseline/CV, perbaikan/threshold, evaluasi/error, fairness/etika, demo, kesimpulan/batas.
Video1–2 menit: form sintetis, hasil bukan diagnosis, login konselor dan antrean;
jangan menampilkan password atau data nyata.

Sebelum tagv1.0: seluruh cek dan review QA selesai; angka laporan=slide=reports,
>=8 APA asli, model card, tautan repo, kontribusi dan AI disclosure terisi;
README diuji orang lain, demo laptop siap. Tidak membuat tag/remote/invite/unggah otomatis.
L7 evaluasi pengalaman mencatat kontribusi, pembelajaran, kesulitan dan perbaikan;
peer assessment rahasia dikirim mahasiswa melalui LMS, bukan di repo publik.


---

# Matriks ketertelusuran

U = Instruksi umum; K = Panduan Kelompok 2; W = writing-block.md.
Sumber lengkap dan checksum: [reference](references/README.md).
"Fondasi" berarti tersedia untuk dilanjutkan; bukan luaran akademik selesai.

| ID | Sumber | Kebutuhan | Implementasi / bukti | Status / pemilik |
|---|---|---|---|---|
| R01 | U §5–7, K §2 | Pengguna, masalah terukur, 5 peran | project-charter.md, task-backlog.md | Template / Salman |
| R02 | U §7 tahap 2, W §5 | Empat layer | architecture.md, app/, app/, ai/, data/ | Fondasi |
| R03 | K §3,7 | 800 sintetis, seed 2, formula dosen | data/generate.py; reference/group-guide.txt | TODO DE-01 / Annisa |
| R04 | K §3,7, W §7 | Delapan fitur urut; gender hanya audit | shared/features.py; test_contracts.py | Fondasi teruji |
| R05 | U §4.1, K §7 | Split stratified 80/20, CV5 seed42, Pipeline | data/preprocess.py; ai/ml/train.py, ai/ml/models.py | Factory teruji; eksperimen TODO |
| R06 | K §4,7 | Dummy, LogReg, RF, MLP | candidate_models() | Factory, bukan model terlatih |
| R07 | K §4,10 | Macro F1, recall tinggi, P/R/F1, CM3x3, high-as-low, ROC-AUC | evaluation/metrics.py; experiment-plan.md | TODO ME-06 / Firdaus |
| R08 | U §4.1, K §4 | Dua perbaikan, CV latih, tabel sebelum/sesudah | ai/ml/improve.py | TODO ME-03/04 |
| R09 | U §7, K §4 | Diagnosis fitting, faktor dan kesalahan | ai/ml/train.py, ai/ml/evaluate.py | TODO ME-02/07 |
| R10 | K §4,8 | POST /screening; 400/503 terkontrol | routes/screening.py; tests/test_api.py | Fondasi teruji dengan mock |
| R11 | K §8–9 | /prioritas terlindungi dan terurut | counselor.py; repository; test_app.py | Fondasi teruji dengan data tes |
| R12 | K §8–9 | Log minimal, consent, bukan diagnosis, kontak | schema.sql; schema consent; templates; .env.example | Fondasi; kontak resmi belum diisi |
| R13 | U §4.1, K §9 | Audit L/P, sample size, k-anonymity, UU PDP | ai/ml/evaluate.py; docs/ETHICS.md; reports/model/model_card.md | TODO QA-01/02 |
| R14 | U §7 tahap 5, K §8 | Enam skenario, model mati, batas | testing-plan.md; tests/ | Kontrak teruji; model final/E2E TODO |
| R15 | U §7,13 | L1–L7, laporan Abstrak Bab1–6, APA>=8 | docs/ templates; deliverables.md | Template, belum laporan selesai |
| R16 | U §7,11 | Commit, logbook, kontribusi, AI disclosure | logbook.md; contributions.md; ai-usage.md | Template; tanpa atribusi fiktif |
| R17 | U §7, K §12 | README, slide8–12, video1–2, tagv1.0 | README.md; deliverables.md | Setup tersedia, rilis TODO |
| R18 | W §9,11 | Artefak terpercaya, classes_, threshold, CSRF, hash, no-store | prediction_service.py; tests/test_model.py | Fondasi teruji |
| R19 | W §13,15,17 | UI lokal, CI, GitHub Flow, panduan agen | app/templates, app/static/css, .github/, AGENTS.md | Fondasi |
| R20 | U §7, K §6 | CP1 2 Des, CP2 7 Des, CP3 10 Des; L6 12 Des 23.59 | deliverables.md; task-backlog.md | Jadwal acuan, status belum diklaim |
| R21 | Module6 hlm.2–4 | Model dimuat sekali, training terpisah serving | ai/ml/predict.py; cache test | Teruji |
| R22 | Module6 hlm.6–7 | Diagram4 lapis, >=3 screenshot skenario serta log | architecture.md, reports/testing/screenshots | QA-04 TODO |
| R23 | Permintaan refactor §7–9 | LLM/RAG opsional, safety dan privasi, tanpa mengganti klasifikasi | ai/llm, ai/rag; assistant.md; tests/ | Fondasi; nonaktif default |


---

# L6 Kerangka laporan teknis — belum laporan final

Judul, nama anggota dan institusi sesuai project-charter.md.

1. Abstrak: masalah/metode/data sintetis/hasil aktual/batas penggunaan.
2. Bab 1 Pendahuluan: latar belakang, tiga rumusan masalah, pengguna dan ruang lingkup.
3. Bab 2 Dasar Teori: multiclass, baseline/LogReg/RF/MLP, macroF1, biaya FN,
   pipeline/CV, etika data kesehatan; sitasi sumber terverifikasi.
4. Bab 3 Metode dan Perancangan: sumber/formula/seed data, kamus, split, empat layer,
   kontrak, dua strategi perbaikan, aturan threshold, consent/privasi.
5. Bab 4 Hasil dan Evaluasi: CV, before/after, test akhir sekali, CM3x3,
   per-classP/R/F1, AUC, recall tinggi, high-as-low; semua angka dari scripts/reports.
6. Bab 5 Pembahasan: diagnosis fitting, error/faktor, fairness L/P beserta n,
   k-anonymity, UU PDP, keterbatasan sintetis dan validasi klinis yang tidak ada.
7. Bab 6 Kesimpulan dan Saran: jawab setiap rumusan masalah, batas hasil, rencana perbaikan.
8. Daftar pustaka **>=8 rujukan APA terverifikasi**. TODO kumpulkan sumber asli:
   dua panduan dosen, dokumentasi sklearn, Flask, UU PDP resmi, dan literatur
   multiclass/evaluasi/fairness. Jangan mengarang judul, DOI, tahun atau penulis.
9. Lampiran: tautan repo, model card, bukti uji, kontribusi anggota, AI disclosure,
   logbook, bukti consent yang boleh dibagikan tanpa identitas.

Setiap tabel/gambar: path artefak, experiment ID, perintah reproduksi dan caption.
PDF akhir, angka dan referensi belum dibuat.


---

# L4 Laporan progres 1 — template satu halaman

Target unggah: 6 Desember 2026 23.59 WIB; CP2 7 Desember, presentasi 5 menit.
Status aktual/penulis/tanggal: TODO.

- Masalah, pengguna dan batas bukan diagnosis: TODO.
- Data: sumber, checksum, n aktual dan distribusi kelas: TODO DE-03.
- Empat kandidat dan tabel CV (tautan reports/model/experiments/hasil_cv.csv): TODO ME-02.
- Matriks awal OOF dan interpretasi; konfirmasi ADR-01: TODO.
- Kendala dan rencana Sprint2, pemilik/tenggat: TODO.
- Bukti commit asli dan tautan LMS: TODO.

Jangan menyalin skor referensi PDF sebagai hasil tim.


---

# L5 Laporan progres 2 — template satu halaman

Target unggah dan CP3: 10 Desember 2026 23.59 WIB. Penulis/tanggal aktual: TODO.

- Dua strategi perbaikan dan hasil_perbaikan.csv: TODO.
- Threshold dipilih hanya OOF latih, tradeoff dan fitting diagnosis: TODO.
- Kasus tinggi terlewat/faktor terkait: TODO.
- Demo /screening, /prioritas, log minimal, kontak resmi: TODO.
- Audit L/P, UU PDP, draft model card: TODO.
- Umpan balik demo, perubahan, penanggung jawab, bukti commit: TODO.


---

# Pernyataan bantuan AI — draft untuk diverifikasi tim

Alat: OpenAI Codex. Lingkup sesi bootstrap: analisis dua PDF dan writing-block.md,
pembuatan fondasi Flask/kontrak/tes/CI/dokumen dan build CSS lokal.
Tidak melatih model, menghasilkan nilai eksperimen, atau menulis kontribusi anggota.

Sesi refactor: audit dan migrasi monorepo, cache inferensi, fondasi LLM/RAG opsional,
tes provider/retrieval/safety, pembaruan dokumen. Tidak memanggil provider nyata,
menciptakan referensi klinis, melatih model atau mengatribusi pekerjaan ke anggota.
Verifikasi aktual sesi refactor: ../technical/refactor-report.md.

Verifikasi teknis bootstrap: lihat implementation-report.md dan reports/testing/starter-checks.md.
Verifikasi manusia/akademik: TODO, semua anggota harus dapat menjelaskan kode dan sumber.
Penggunaan AI tidak menghapus kewajiban sitasi kode/teks/gambar pihak lain.

| Tanggal | Anggota pengguna | Alat/versi | Bagian dibantu | Cara verifikasi | Bukti |
|---|---|---|---|---|---|
| TODO | TODO | TODO | TODO | TODO | TODO |

Isi sesi berikut secara faktual; jangan menambahkan identitas reviewer atau persetujuan fiktif.

