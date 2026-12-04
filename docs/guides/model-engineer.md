# Model Engineer — Firdaus Saputra

## Apa tugas saya?

Melatih, membandingkan, memperbaiki dan mengekspor klasifikasi stres
(ME-01–ME-07). Kandidat wajib: DummyClassifier, Logistic Regression,
Random Forest dan MLP. LLM/RAG opsional; klasifikasi tetap prioritas.

## Folder mana yang harus saya buka?

- `ai/ml/`: models.py, train.py, improve.py, evaluate.py dan predict.py.
- `ai/ml/models.py` dan `artifacts/`: ekspor model/metadata.
- `data/datasets/`, `data/preprocess.py` dan `shared/`: data serta kontrak.
- `reports/model/`, `docs/ARCHITECTURE.md` dan `docs/API.md`:
  bukti eksperimen dan aturan integrasi.

## Apa yang harus saya kerjakan terlebih dahulu?

1. Terima data tervalidasi dari Annisa; pastikan delapan fitur, tanpa ID/gender.
2. Gunakan split stratified 80/20 seed 42; segel test selama seleksi.
3. Bandingkan empat kandidat dengan CV stratified lima fold seed 42 pada latih.
   StandardScaler wajib berada dalam pipeline Logistic Regression dan MLP.
4. Uji minimal dua strategi perbaikan, misalnya class weights dan grid parameter;
   bandingkan sebelum/sesudah pada fold sama. Pilih model/threshold dari CV latih.
5. Bekukan pilihan, baru evaluasi test akhir sekali. Catat macro F1, recall tinggi,
   precision/recall/F1 per kelas, confusion matrix 3×3, AUC bila terdefinisi,
   tinggi salah menjadi rendah, diagnosis fitting dan analisis kesalahan.

## Bagaimana menjalankan hasil pekerjaan saya?

Setelah [setup](development.md), dari root proyek:

```powershell
rtk proxy .venv/Scripts/python.exe -m pytest tests/test_model.py tests/test_data.py -q
```

Ini memeriksa kontrak/inferensi, bukan menjalankan eksperimen. Alur train,
compare, evaluasi dan ekspor masih TODO; belum ada CLI pelatihan lengkap.
Saat menyelesaikannya, dokumentasikan perintah reproduksi, seed, konfigurasi,
versi dan lokasi hasil di `reports/model/experiments/`.

## Apa yang harus saya serahkan kepada ketua?

Kode dan perintah reproduksi, tabel CV/perbaikan, evaluasi akhir, confusion matrix,
analisis kesalahan, model card dan kendala. Serahkan model.joblib serta metadata.json
di `ai/ml/artifacts/` lewat media tim karena diabaikan Git.
Metadata mengikuti kontrak; buktikan prediksi sama setelah reload.
Berikan Fajar artefak tepercaya, Najla prediksi/label test dan gender audit offline.
Sertakan task ID, bukti nyata dan logbook; jangan mengisi skor rekaan.
