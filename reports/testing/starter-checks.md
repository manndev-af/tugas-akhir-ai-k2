# Bukti pemeriksaan starter

Catatan pembaruan: Node.js/Tailwind sudah dihapus atas permintaan pengguna.
Perintah build aset di bawah hanya bukti historis, bukan langkah setup saat ini.
CSS biasa kini disunting langsung di app/static/css/global.css.

Lingkungan eksekusi: Windows PowerShell; CPython3.12.13 virtualenv `.venv`;
uv0.12.7, Node22.13.1, npm10.9.2. Versi runtime aktual dikunci requirements.txt,
dev requirements-dev.txt; Tailwind4.3.5 dan CLI dikunci package-lock.json.

| Pemeriksaan | Perintah setelah awalan `rtk proxy` | Hasil aktual |
|---|---|---|
| Python/runtime | uv venv --python 3.12 .venv | Terbuat, CPython3.12.13 |
| Dependencies | uv pip install --python .venv/Scripts/python.exe -r requirements-dev.txt | Checked33 packages, sukses |
| Kompatibilitas | uv pip check --python .venv/Scripts/python.exe | Semua33 paket terpasang kompatibel |
| Unit+integrasi | .venv/Scripts/python.exe -m pytest -q | **42 passed in 19.25s** |
| Ruff lint | .venv/Scripts/python.exe -m ruff check . | All checks passed |
| Ruff format | .venv/Scripts/python.exe -m ruff format --check . | Lulus |
| Smoke | .venv/Scripts/python.exe run.py --smoke-test | PASS startup,4 rute publik,401 prioritas,400 tanpa CSRF |
| Setup nyata | .venv/Scripts/python.exe run.py --setup | Secret lokal dan SQLite siap, tanpa data screening |
| Server lokal | .venv/Scripts/python.exe run.py | Berjalan127.0.0.1:5000, debug off; dihentikan setelah cek |
| Aset | npm run build:css | Build lokal lulus |
| Node lockfile | npm ci | Sukses; audit35 packages,0 vulnerabilities |
| Browser MCP | new_page localhost/screening | **Tidak berjalan**: EPERM mkdir C:\Users\Asus\.cache\chrome-devtools-mcp\chrome-profile |
| GitHub Actions | Workflow disiapkan | Belum dijalankan remote |
| Linux | Setup/CI disiapkan | Belum dijalankan lokal |

Tes memakai model fixture **TEST ONLY** dengan urutan kelas sengaja berbeda,
serta DB temporer. Probabilitas dan kategori fixture bukan performa model.
Tidak ada hasil CV/test, fairness atau enam skenario terhadap model final.
Catatan ini merupakan bukti historis sebelum refactor. Cakupan/TODO sekarang:
docs/ARCHITECTURE.md; hasil refactor: docs/ARCHITECTURE.md.
Laporan uji final tetap template terpisah.
