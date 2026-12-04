# Project Manager — Muhammad Salman Alfarisi

## Apa tugas saya?

Mengatur pembagian kerja, dependensi, review kontrak, integrasi dan kelengkapan
luaran akademik. Kerjakan PM-01–PM-04 di [backlog](../TASKS.md).
Tetap berkontribusi kode pada kontrak bersama atau CI, serta dokumentasi dan presentasi.

## Folder mana yang harus saya buka?

- `docs/TASKS.md`, `PROJECT.md` dan `LOGBOOK.md`: tugas, charter dan kontribusi.
- `docs/ARCHITECTURE.md` dan `API.md`: arsitektur, keputusan serta kontrak.
- `docs/PROJECT.md`, `ETHICS.md` dan `docs/references/`: persyaratan serta sumber dosen.
- `shared/`, `.github/` dan `README.md`: kontrak bersama, CI dan setup.

## Apa yang harus saya kerjakan terlebih dahulu?

1. Baca `AGENTS.md` dan tiga referensi dosen; cocokkan dengan bagian traceability dalam PROJECT.md.
2. Konfirmasi ADR-01/02/03 pada dosen; catat jawaban sebenarnya di docs/ARCHITECTURE.md.
3. Atur urutan data tervalidasi, model terpilih, integrasi aplikasi, lalu QA final.
4. Untuk setiap task, catat pemilik, acceptance criteria, dependensi dan bukti review.
   Perubahan modul anggota lain perlu alasan dan dampak tertulis.

## Bagaimana menjalankan hasil pekerjaan saya?

Siapkan lingkungan lewat [panduan development](development.md). Semua perintah
dijalankan dari root proyek memakai PowerShell; tanpa RTK, hapus awalan `rtk proxy`.

```powershell
rtk proxy .venv/Scripts/python.exe -m ruff check .
rtk proxy .venv/Scripts/python.exe -m ruff format --check .
rtk proxy .venv/Scripts/python.exe -m pytest -q
rtk proxy .venv/Scripts/python.exe run.py --smoke-test
```

Bandingkan bukti aktual dengan acceptance criteria; tes mock bukan bukti kualitas model.

## Apa yang harus saya serahkan kepada ketua?

Sebagai ketua, konsolidasikan perubahan dan bukti kelima anggota: status task,
keputusan dosen, hasil review, laporan uji, logbook dan kontribusi asli.
Periksa paket L1–L7 di [daftar luaran](../PROJECT.md): laporan,
referensi terverifikasi, model card, slide dan video. Final 12 Desember 2026
23.59 WIB; presentasi 14 Desember. Publikasi dan tag rilis menunggu otorisasi dan QA.
