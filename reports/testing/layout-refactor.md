# Verifikasi penyederhanaan struktur

Perubahan: apps/api + apps/web menjadi app; ai/machine_learning menjadi ai/ml;
modul SQLite, ML, konfigurasi LLM dan helper RAG digabung tanpa menghapus kemampuan.
Data dan tes diratakan; dokumen akademik/proyek digabung ke enam dokumen utama.
Panduan anggota diganti nama sesuai peran. Inventaris: docs/directory-tree.txt.

Perintah dari root proyek (PowerShell):

```powershell
rtk proxy .venv/Scripts/python.exe -m pytest -q
rtk proxy .venv/Scripts/python.exe -m ruff check .
rtk proxy .venv/Scripts/python.exe -m ruff format --check .
rtk proxy .venv/Scripts/python.exe run.py --smoke-test
```

Baseline sebelum migrasi: 84 tes lulus dalam 14.53 detik.
Setelah migrasi: 90 tes lulus dalam 18.18 detik; enam kasus tambahan memeriksa
halaman chatbot tanpa panggilan provider, fallback service, serta CSS empat halaman.
Seluruh 84 kasus sebelumnya dipertahankan dalam tests/ datar.
Smoke test lulus memakai SQLite sementara; hash DB dan secret lokal sama saat migrasi.
Ruff lint dan format lulus (68 file Python). Sebanyak 55 tautan lokal valid;
kelima panduan peran tetap berisi tepat lima bagian. Folder lama sudah dihapus.
Pemetaan dan checksum awal ada di docs/references/simplification-manifest.json.

Halaman /chatbot hanya informasi status; POST tidak tersedia. LLM/RAG tetap nonaktif
default. Tidak ada chatbot.js/prioritas.js kosong karena perilakunya belum digunakan;
komponen ui.html tetap diperlukan oleh template form/alert/empty.
Artefak model dan dataset belum dibuat; TODO akademik tetap milik anggota.

Pemeriksaan browser tidak dapat dijalankan: Chrome DevTools mengembalikan
EPERM saat membuat C:\Users\Asus\.cache\chrome-devtools-mcp\chrome-profile.
Hasil tes Flask tidak menggantikan pemeriksaan visual/mobile oleh Fajar/Najla.
Tidak ada panggilan API eksternal, publikasi, commit atau eksperimen model baru.
