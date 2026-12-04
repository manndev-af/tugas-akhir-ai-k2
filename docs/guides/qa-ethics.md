# QA & Ethics — Najla Mutiara Thamrin

## Apa tugas saya?

Menguji fungsi, privasi, akses dan fairness; menulis bukti pengujian, review etika
dan model card (QA-01–QA-04). Pastikan hasil bersifat screening pendidikan,
bukan diagnosis; konseling sukarela tanpa konsekuensi akademik.

## Folder mana yang harus saya buka?

- `tests/`: test_data.py, test_model.py, test_api.py, test_chatbot.py, test_privacy.py dan test_fairness.py.
- `ai/ml/evaluate.py`: audit offline.
- `reports/testing/`, `reports/ethics/`, `reports/testing/screenshots/` dan
  `reports/model/model_card.md`: bukti dan batas penggunaan.
- `docs/ETHICS.md`, `docs/ARCHITECTURE.md` dan `docs/references/`:
  consent, etika, skenario serta ketentuan dosen.

## Apa yang harus saya kerjakan terlebih dahulu?

1. Baca rencana uji; jalankan tes awal dan catat kegagalan sebenarnya.
2. Uji input/rentang, consent, CSRF, login/otorisasi, kondisi model tidak tersedia,
   urutan kelas, threshold dan minimisasi log memakai fixture sementara.
3. Setelah model final tersedia, jalankan enam skenario akademik serta uji browser;
   ambil minimal tiga screenshot input sintetis berbeda bersama Fajar.
4. Audit recall tinggi L/P, jumlah anggota/positif tiap grup dan disparity.
   Grup tanpa kasus positif dilaporkan tidak terdefinisi. Tinjau k-anonymity,
   consent, akses/retensi dan UU PDP dari sumber resmi; catat keterbatasan.

Fairness membutuhkan label/prediksi final dan gender offline dari Firdaus;
gender tidak boleh menjadi fitur atau isian aplikasi. Review keselamatan assistant
bersifat opsional, tanpa menunda klasifikasi.

## Bagaimana menjalankan hasil pekerjaan saya?

Ikuti [setup](development.md), lalu dari root proyek:

```powershell
rtk proxy .venv/Scripts/python.exe -m pytest -q
rtk proxy .venv/Scripts/python.exe -m ruff check .
rtk proxy .venv/Scripts/python.exe -m ruff format --check .
rtk proxy .venv/Scripts/python.exe run.py --smoke-test
```

Untuk pemeriksaan browser, jalankan run.py lalu buka http://127.0.0.1:5000.
`audit_high_risk_recall(...)` masih TODO, belum memiliki CLI. Setelah implementasi,
catat perintah audit dan sumber keluaran model di `reports/ethics/`.
Tes fixture bukan bukti performa atau fairness model final.

## Apa yang harus saya serahkan kepada ketua?

Laporan uji berisi perintah, lingkungan, hasil aktual dan bug beserta langkah
reproduksi; bukti enam skenario, screenshot dan audit fairness dengan ukuran grup.
Sertakan review consent/UU PDP/k-anonymity, model card, risiko tersisa dan rekomendasi
kelayakan demo. Sertakan task ID dan logbook; jangan menyatakan aman, disetujui
atau lulus bila belum ada bukti. Hindari identitas mahasiswa pada seluruh bukti.
