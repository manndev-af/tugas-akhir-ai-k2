# Etika, privasi, dan rencana kajian UU PDP

Owner: Najla, dibahas seluruh tim. Status: draft rekayasa; kajian hukum dan tata kelola
data nyata belum selesai. Hanya profil sintetis untuk demo saat ini.

Hasil bukan diagnosis medis/psikologis; model sintetis belum tervalidasi klinis.
Tidak boleh dipakai untuk hukuman akademik, menolak bantuan, atau memberi label publik.
Mahasiswa bebas menolak konseling tanpa konsekuensi akademik. Konselor meninjau semua prioritas.
Kontak resmi harus dikonfigurasi operator; starter tidak mengarang kontak kampus.

Kontrol fondasi: consent eksplisit per request, delapan fitur tervalidasi, tanpa
nama/NIM/email/gender pada aplikasi, tanpa jawaban mentah pada DB, UUID acak,
akses antrean via role konselor, hash password, CSRF, session HttpOnly/SameSite,
no-store, CSP, SQL berparameter, .gitignore data/secret, tidak memakai localStorage.
Probabilitas hanya di tabel antrean terpisah. Tabel terpisah bukan batas akses
untuk pihak yang sudah bisa membaca file DB; batasi akses OS dan backup.

Kajian awal UU No.27 Tahun 2022 (wajib verifikasi teks resmi sebelum menyimpulkan kepatuhan):

| Acuan untuk ditinjau | Relevansi proyek | Bukti yang harus dilengkapi |
|---|---|---|
| Pasal 4 | Data kesehatan termasuk data pribadi spesifik; pseudonim belum tentu anonim | Inventaris data dan risiko identifikasi ulang |
| Pasal 20–22 | Dasar pemrosesan dan persetujuan/informasi jelas | Penanggung jawab, tujuan, versi consent, bukti persetujuan terpisah |
| Pasal 27–29 | Pemrosesan terbatas, sesuai tujuan dan ketepatan | Minimisasi, batas penggunaan sintetis, mekanisme koreksi |
| Pasal 35–39 | Keamanan, kerahasiaan dan akses | Kontrol OS/backup, akun konselor, threat review |
| Pasal 42–44 | Pengakhiran, penghapusan dan pemusnahan | Jadwal retensi dan prosedur penghapusan yang diuji |
| Pasal 46 | Pemberitahuan kegagalan pelindungan | SOP penanganan insiden dan penanggung jawab |

Sumber resmi untuk diverifikasi: https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022
Starter bukan klaim kepatuhan hukum. Jangan kumpulkan data nyata sebelum pemilik
proses, kontak, retensi, hak subjek, bukti consent, akses dan respons insiden disetujui.

TODO QA-01: audit recall tinggi L/P offline, n kelompok dan n positif, selisih recall,
ketidakpastian dan dugaan penyebab. Grup tanpa positif dilaporkan tidak terdefinisi.
Jangan menganggap recall setara dari sampel kecil atau data sintetis saja.

TODO QA-02 k-anonymity: pilih quasi-identifiers yang relevan (semester/beban_sks/IPK
dan kombinasi gaya hidup); hitung ukuran kelas ekuivalensi serta minimum k sebelum
rilis turunan nyata. Pertimbangkan binning/supresi, laporkan kehilangan informasi.
ID acak sendiri tidak menjamin k-anonymity. Data sintetis: jelaskan keterbatasan
dan mengapa penilaian pada individu nyata belum berlaku. Jangan unggah data nyata mentah.


---

# Lembar persetujuan — draft, belum untuk pengumpulan nyata

Mindly, Kelompok 2 S1 Informatika FT Universitas Negeri Padang,
proyek pendidikan Artificial Intelligence: prioritas tawaran konseling.
Hasil bukan diagnosis, model sintetis belum tervalidasi klinis.

Isian rencana: delapan fitur akademik/gaya hidup/dukungan sosial.
Tidak meminta nama, NIM, email atau gender pada form aplikasi.
Jawaban diproses sekali untuk inferensi; audit berisi ID acak/waktu/kategori;
probabilitas tinggi disimpan terpisah untuk tinjauan konselor berwenang.
Tidak ada pemetaan ID acak ke identitas atau kontak mahasiswa pada starter.

Partisipasi sukarela. Menolak atau berhenti tidak memiliki konsekuensi akademik.
Tawaran konseling juga boleh ditolak. Risiko: kesalahan klasifikasi dan stigma
jika hasil bocor; jangan membagikan hasil orang lain. Manfaat tidak dijamin.

Sebelum pengumpulan nyata, tim wajib mengisi dan menyetujui:
- Pengendali/penanggung jawab dan kontak hak subjek: TODO.
- Kontak layanan konseling resmi: TODO, verifikasi pihak kampus.
- Retensi, tujuan penggunaan lanjutan dan cara meminta penghapusan: TODO.
- Bukti consent terpisah (versi/waktu), akses dan penarikan: TODO.
- Kuesioner tambahan >=60 responden; gender opsional hanya untuk audit offline,
  tujuan dan kontrolnya dijelaskan terpisah. Tidak boleh mengaitkan identitas mentah.

Teks aplikasi awal: "Saya memahami hasil bukan diagnosis dan menyetujui pemrosesan
delapan jawaban untuk screening, pencatatan minimal, serta antrean tinjauan konselor.
Saya boleh menolak konseling tanpa konsekuensi akademik."
Saat ini gunakan profil sintetis; checkbox bukan pengganti proses tata kelola nyata.

