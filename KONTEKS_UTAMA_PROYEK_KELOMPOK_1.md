# Konteks Utama Proyek Sosial (Tubes) KWN — Kelompok 1 ("Peduli Kampus")

> **Dokumen ini adalah sumber kebenaran (*single source of truth*) untuk seluruh anggota Kelompok 1 maupun AI Agent mana pun yang membuka repositori/folder `Kewarganegaraan`.**
> **Pembaruan terakhir:** Kamis, 17 Desember 2026 (Malam) — Menjelang tenggat pengumpulan `17 Des 2026` & presentasi luring `18 Des 2026`.

---

## 1. Apakah Sudah Ada File Konteks `.md` Sebelumnya?

Ya, **sebelumnya sudah ada dokumen `.md`, tetapi terpisah dan belum merangkum kondisi akhir lintas bidang**:

1. **Khusus Codebase Website (masih aktif & wajib dibaca jika menyentuh kode web):**
   - `Tubes website/web-donasi-transparan/docs/README.md` (indeks dokumentasi web)
   - `Tubes website/web-donasi-transparan/docs/01-RANGKUMAN-PERCAKAPAN-PROYEK.md` s.d. `04-CATATAN-PERUBAHAN-UI-OPEN-COLLECTIVE.md` (mencatat keputusan arsitektur, refactor UI ala Open Collective, pembatasan Super Admin, serta pemisahan peran *Pencatat Dana* & *Pemeriksa/Penyetuju* hingga commit `bedfdcc`).
2. **Perencanaan & Audit Kelayakan Proyek Sosial (per 14 Des 2026, sebagian sudah dilampaui aksi 17 Des):**
   - `perencanaan dan analisis/ANALISIS_KELAYAKAN_OPERASIONAL_RESMI_WEBSITE.md` (audit keamanan teknis commit `35189a2` & roadmap 3 fase menuju Ditmawa/PuTI).
   - `perencanaan dan analisis/CHECKLIST_LUARAN_PROYEK_SOSIAL_KELOMPOK_1.md` (rencana kerja per 14 Des 2026 — **catatan:** masih memuat instruksi sebelum kunjungan Ditmawa, outreach 6 email, wawancara mahasiswa umum, dan pembuatan video final).
3. **Panduan Lapangan & Bahan Video:**
   - `panduan simulasi/PANDUAN_SIMULASI_LIVE_WEBSITE.md`, `SKRIP_SOSIALISASI_ASTACALA.md`, `PANDUAN_KUNJUNGAN_DITMAWA.md`
   - `bahan video tubes/DAFTAR_BAHAN_VIDEO.md` & `bahan video tubes/04_slot_bahan_tambahan_belum_ada/README_DAFTAR_SS.md`

**Kesimpulan:** Belum ada satu dokumen `.md` tingkat proyek yang menyatukan keseluruhan alur **Riset UTS -> Website Live -> Sosialisasi Lapangan -> Video Final -> Laporan PDF -> PPT Presentasi Akhir**. File ini dibuat untuk mengisi celah tersebut.

---

## 2. Identitas Proyek & Tim (Data Resmi Terverifikasi)

- **Mata Kuliah:** Pendidikan Kewarganegaraan (Kelas `BS1TK-47-REG-03`)
- **Program Studi / Kampus:** S1 Teknik Komputer, Fakultas Teknik Elektro, Telkom University
- **Dosen Pengampu:** Dr. Epin Saepudin, M.Pd.
- **Nama Proyek Sosial:** **Peduli Kampus** — *Platform Donasi Terbuka Berbasis Web (Open-Ledger) Multi-UKM untuk Transparansi Dana Sosial Organisasi Mahasiswa*
- **Link Penting:**
  - Website Live (24/7): `https://peduli-kampus-donasi.netlify.app/`
  - Preprint Riset UTS (ResearchGate DOI): `10.13140/RG.2.2.25792.49927`
  - Google Form Uji Coba (4 pertanyaan singkat): `https://docs.google.com/forms/d/e/1FAIpQLSelsx6FgAslaY46wJcJPSo0Utnl9uAuOzCwCN4b_EKdu7C77Q/viewform`
  - GitHub Dokumen & Arsip Proyek: `https://github.com/Garnie104/Kewarganegaraan_2026_solid` (branch `main`)
  - GitHub Codebase Website (sub-repo terpisah): `AhmadGhazaliELFaruqiHsb/web-donasi-transparan`

### Anggota Kelompok 1 & Pembagian Sub-Tim
| No | Nama Lengkap | NIM (Wajib Persis) | Peran Sub-Tim |
|---|---|---|---|
| 1 | Rahmad Hamdi Siregar | `101032330026` | Tim Konsep & Materi |
| 2 | Muhammad Al Qarnie | `101032330043` | Tim Konsep & Materi |
| 3 | Daffa Hermansyah | `101032330090` | Tim Produksi & Media / Rekayasa |
| 4 | Muhammad Azhar Ismail | `101032300061` | Tim Sistem & Dokumentasi |
| 5 | Ahmad Ghazali El-Faruqi Hsb | `101032330080` | Tim Sistem & Dokumentasi |
| 6 | Farrel Erza Farandi | `101032330169` | Tim Produksi & Media |

> **PERINGATAN DATA NIM:** NIM **Muhammad Azhar Ismail** yang benar adalah `101032300061` (nol empat digit tengah `300061`, **bukan** `101032330061`). Salah ketik `101032330061` masih ditemukan di halaman 12 bagian VI `Laporan_Pelaksanaan_Kegiatan_Proyek_Sosial_Peduli_Kampus_Kelompok_1.pdf` dan di `CHECKLIST_LUARAN_PROYEK_SOSIAL_KELOMPOK_1.md`. Segera perbaiki jika merevisi PDF/checklist.

---

## 3. Kronologi Lengkap Proyek Hingga Kondisi Saat Ini (17 Des 2026 Malam)

### Tahap A — Proyek Riset UTS (1–10 Nov 2026) — Selesai
- **Metode & Sampel:** Survei $N = 30$ mahasiswa aktif Telkom University + wawancara triangulasi 4 informan kunci (Sekretaris & Bendahara UKM Astacala/Ormawa X, donatur aktif `AN`, calon donatur kritis `AR`).
- **Temuan Kunci ($N = 30$):**
  - `93,3%` (`28/30`) menuntut update saldo rutin/real-time.
  - `86,7%` (`26/30`) mewajibkan lampiran foto nota belanja asli.
  - `76,7%` (`23/30`) khawatir dana ditampung rekening pribadi panitia & abai rincian kas.
  - `43,3%` (`13/30`) mengaku ragu berdonasi.
- **Landasan Nilai & Regulasi:** Pancasila Sila ke-2 & Sila ke-5, SDGs 16, Fraud Triangle (Cressey), ISAK 35, UU No. 9/1961 jo. Permensos 8/2021, KUHP UU 1/2023 Pasal 486–488, Peraturan Rektor Tel-U PU.010/2020, UU PDP No. 27/2022.
- **Bukti Terarsip (`dokumen fix/`):** Laporan UTS PDF, Poster UTS, Esai Kumparan, dan Bukti Publish ResearchGate (`DOI: 10.13140/RG.2.2.25792.49927`).

### Tahap B — Pembangunan Platform Website Live (20 Nov–14 Des 2026) — Selesai & Aktif 24/7
- **Arsitektur Web (`Tubes website/web-donasi-transparan/`):** Next.js + PostgreSQL (9 tabel transaksional ACID) + Netlify Blobs/Supabase/disk lokal.
- **Fitur Utama yang Aktif di `peduli-kampus-donasi.netlify.app`:**
  1. **Beranda (`/`)**: Ringkasan *Catatan Dana Bersama* real-time dan kartu program resmi terverifikasi per UKM dengan UI bersih bergaya *Open Collective* (bebas istilah kriptografi rumit di halaman depan).
  2. **Donasi Rekening Resmi (`/program/[slug]`)**: Jalur otomatis & **Transfer Manual Rp 0 potongan** langsung ke rekening resmi UKM, opsi tampil **Anonim** (kontak dienkripsi AES-256-GCM).
  3. **Laporan Dana (`/transparansi`) & LPJ Resmi (`/transparansi/lpj`)**: Kartu saldo, grafik posisi kas per program, foto nota belanja asli, ekspor CSV publik, dan LPJ PDF ber-QR (*status buku kas VALID & UTUH*).
  4. **Cek Donasi (`/cek-donasi`)**: Melacak kode referensi (mis. `DON-2026-GW001`) dan mencetak **Kuitansi Digital ber-QR**.
  5. **Pendaftaran Multi-UKM (`/daftar-ukm`) & Panel Pengelola (`/admin`)**: Wajib 2 orang berbeda (**Pencatat Dana** dan **Pemeriksa/Penyetuju**), melampirkan SK & buku tabungan (`priv_*` diblokir `403 Forbidden` bagi publik), login Scrypt + 2FA TOTP RFC 6238, serta isolasi kas antar-UKM (`assertOrgAccess`).
  6. **Pengawasan Super Admin (konsep untuk Ditmawa):** Hanya memverifikasi legalitas SK/KTM/rekening UKM & memantau Audit Log; **tidak bisa** mencairkan atau menyetujui kas harian UKM.

### Tahap C — Implementasi Sosialisasi Lapangan & Validasi (14–17 Des 2026) — Selesai
1. **Sosialisasi & Uji Coba UKM Astacala (14 Des 2026, 20.00 WIB):** Demo live saat rapat rutin; wawancara pengurus (Emir Rasyid); terekam di Google Form (**N = 5 responden** UKM: Georgin, Gisela, Valda, Emir Rasyid, Safa Dinar Aulia -> **80% / 4 dari 5** menilai *sangat bermanfaat & layak berkelanjutan*, **20%** *cukup bermanfaat*; fitur terpercaya: Laporan Dana Terbuka `80%`, Bukti Foto Nota `60%`, Kuitansi QR & 2 Pengurus `40%`, Ekspor LPJ PDF/CSV `20%`).
2. **Kunjungan Kelembagaan ke Ditmawa Telkom University (17 Des 2026):**
   - Pengajuan izin via WhatsApp Layanan Ormawa Ditmawa (`+62 821-2007-8228` pukul `09.07 WIB`, mendapat balasan otomatis tiket layanan `tel-u.ac.id/layanantiketormawa`).
   - Kunjungan langsung ke Kantor Ditmawa di Gedung Pelampong Lantai 1 (foto: `sosialisasi ke ditmawa.jpeg`); staf menerima pemaparan singkat & meminta kelompok menunggu tindak lanjut administratif.
3. **Outreach Resmi via Email (17 Des 2026, 15.43–16.04 WIB):** Pengiriman penawaran + link web + link Google Form ke **6 Ormawa/UKM lintas fakultas**: UKM KSR PMI, UKM SEARCH, HMTK, BEM FEB, HIMA Data Science, dan BEM KEMA FKSTE.
4. **Uji Coba & Testimoni Mahasiswa Umum (17 Des 2026):** Pengujian langsung di HP serta wawancara 3 mahasiswa umum sebagai calon donatur (`bahan video tubes/video_20261217_164317.mp4`).

### Tahap D — Produksi Video Final & Dokumen Luaran (17 Des 2026) — Kondisi Terbaru
1. **Video Kegiatan Final (`bahan video tubes/Video_Final_Tubes_KWN_Kelompok_1.mp4`) — SELESAI RENDER LOKAL:**
   - Durasi `00:04:00.10`, resolusi `1280x720` (720p), aspek `16:9` landscape, `30 fps` (memenuhi batas ketentuan maks. 5 menit, min. 720p, 16:9).
   - Menggabungkan intro Canva, 7 file narasi AI ElevenLabs, rekaman screen demo web, dokumentasi riset UTS, foto & klip wawancara Astacala, foto kunjungan Ditmawa + 6 bukti email, klip testimoni 3 mahasiswa umum, roadmap 3 fase, dan closing.
   - **Status upload medsos:** Sudah dicoba unggah ke YouTube Studio (draft `https://youtu.be/mgUX9PGQ...` terkendala verifikasi fitur lanjutan YouTube saat mengklik visibilitas/link eksternal) dan sedang disiapkan alternatif unggah IG Reels/Video + tag `@dcs.telkomuniversity @telkomuniversity #SDGS16# #kampusberdampak#`. **Belum ada tautan tayang final + data analitik medsos yang masuk ke PPT/Laporan.**
   - *Catatan Git:* File `.mp4` & `.mp3` sengaja di-ignore oleh `.gitignore` agar push GitHub ringan (lihat Bagian 5).
2. **PPT Presentasi Akhir (`dokumen fix/Presentasi_Akhir_Proyek_Sosial_Peduli_Kampus_Kelompok_1_Revisi.pptx`) — BARU DITAMBAHKAN (13 Slide, 22 Media):**
   - Sudah sangat kuat secara struktur akademik, hukum, teknis web, audit `35189a2`, bobot penilaian dosen (**Keberlanjutan 70%**, **Kreativitas 15%**, **Manfaat 15%**), bukti sosialisasi Astacala + Ditmawa + 6 email + grafik Google Form bersih, serta refleksi seluruh 6 anggota.
   - **Ketidaksesuaian/Celah Penting yang Teridentifikasi (lihat Bagian 4).**
3. **Laporan Pelaksanaan Kegiatan PDF (`dokumen fix/Laporan_Pelaksanaan_Kegiatan_Proyek_Sosial_Peduli_Kampus_Kelompok_1.pdf`) — BARU DITAMBAHKAN (13 Halaman):**
   - Sudah memenuhi struktur resmi poin `(a)` s.d. `(f)` panduan tugas (Ringkasan, Latar Belakang + Tabel 1, Tujuan & Manfaat, Pelaksanaan + Tabel 2 & 3, Dokumentasi Astacala/Ditmawa/6 Email/Form N=5, Evaluasi & Pembagian Kerja Tabel 4, Roadmap 3 Fase Tabel 5, Refleksi 6 anggota, Kesimpulan, serta 17 Daftar Pustaka APA).
   - **Ketidaksesuaian/Celah Penting yang Teridentifikasi (lihat Bagian 4).**
4. **Poster Kegiatan Akhir:**
   - Di `dokumen fix/`, saat ini baru tersedia **Poster UTS** (`Poster_Transparansi_Pengelolaan_Donasi.*`). Belum ada file baru khusus *Poster Kegiatan Proyek Sosial Akhir* (jika wajib menyertakan dokumentasi pelaksanaan, QR web/video, serta logo/identitas akhir sesuai ketentuan 8 poin di `panduan tugas/PANDUAN DAN KETENTUAN LUARAN PROYEK.pdf`).

---

## 4. Temuan Audit Kritis pada PPTX & Laporan PDF Terbaru (Wajib Diketahui Tim)

Jika masih sempat direvisi sebelum dikumpulkan atau sebelum presentasi luring 18 Des 2026, perhatikan 5 poin temuan berikut:

1. **Kontradiksi Narasi "Video Diganti Website" vs Keberadaan Video Final:**
   - Baik `PPTX` (Slide 1, 2, 5, 10) maupun `Laporan PDF` (Halaman 2, 5, 11) menulis *"Pengganti Video -> Website Aplikatif 24/7"* / *"luaran pembuatan video digantikan dengan pembangunan website"*.
   - **Realitas:** Video kegiatan final `Video_Final_Tubes_KWN_Kelompok_1.mp4` (4 menit 0 detik, sudah memuat video demo web + wawancara Astacala + Ditmawa + **testimoni 3 mahasiswa umum**) sebenarnya **sudah selesai dibuat** dan akan diunggah ke medsos. Jika dosen tetap mengacu pada rubrik resmi (`panduan tugas/Proyek Sosial-PKN.docx` yang meminta *"Analisa hasil video di media massa"* & link unggahan video dengan hashtag `#SDGS16# #kampusberdampak#`), lebih aman menyelaraskan kalimatnya menjadi: **"Proyek utama diwujudkan dalam aplikasi Website Live 24/7 Peduli Kampus, disertai dokumentasi Video Kegiatan (4 menit) pada tautan media sosial berikut"** — bukan seolah-olah tidak ada video sama sekali.
2. **Testimoni Mahasiswa Umum (3 Orang) Belum Masuk ke PPTX & PDF:**
   - Di PPTX & Laporan PDF, dokumentasi lapangan baru menuliskan *Astacala (14 Des, N=5 Form)*, *Ditmawa (17 Des)*, dan *Email 6 Ormawa (17 Des)*.
   - Padahal pada 17 Des sore, kelompok sudah mengambil video uji coba & wawancara **3 mahasiswa umum** (`video_20261217_164317.mp4`) sebagai calon donatur yang masuk di Scene 6 video final. Memasukkan poin ini di PPT/presentasi lisan memperkuat validasi sisi *"masyarakat/calon donatur"*.
3. **Inkonsistensi Kecil Angka & NIM:**
   - **NIM Muhammad Azhar Ismail:** Halaman 1 PDF benar (`101032300061`), PPTX Slide 1 & Slide 13 benar (`101032300061`), **tetapi Halaman 12 poin 4 PDF tertulis salah `101032330061`**.
   - **Jumlah Responden Form di Slide 5 vs Slide 9 PPTX:** Pada Slide 5 kotak Tahap 5 tertulis `Rekap Form N=6`, sedangkan Slide 9, Slide 10, dan Laporan PDF menuliskan `N = 5` (dan hasil inspeksi Google Form terakhir memang 5 responden). Pastikan disamakan menjadi `N = 5` (atau perbarui jika ada responden baru yang masuk).
4. **Kebersihan Gambar di PPTX & PDF — AMAN (Terverifikasi):**
   - Pengecekan 22 media di PPTX dan seluruh gambar di PDF memastikan bahwa screenshot uji coba kotor/meme lama (`Screenshot (2473)` / `2478`) **TIDAK** ikut masuk. Gambar UI web (`1904x1038`) dan grafik Google Form (`945x445` & `945x450`) semuanya versi bersih.
5. **Kolom Analisa Video Media Massa & Poster Kegiatan:**
   - PPTX belum memuat slide khusus *Tautan & Analisa Hasil Video di Media Massa* karena video memang baru selesai dirender malam ini dan belum selesai dipublikasikan saat PPTX disusun.
   - Poster di `dokumen fix/` masih Poster UTS.

---

## 5. Peta Struktur Folder & Batasan Repositori GitHub

Repositori ini menggunakan **dua repo Git terpisah** agar riwayat web dan arsip dokumen tidak saling bentrok:

```text
Kewarganegaraan/                         -> Repo utama: Garnie104/Kewarganegaraan_2026_solid (branch: main)
├── KONTEKS_UTAMA_PROYEK_KELOMPOK_1.md   -> (File ini) Konteks menyeluruh proyek untuk tim & AI agent
├── .gitignore                           -> Mengabaikan web-donasi-transparan/, .vscode/, *.mp4, *.mp3, raw poster 24MB
├── panduan tugas/                       -> Ketentuan & rubrik resmi dari dosen (.pdf, .docx)
├── penilaian dosen terhadap draf/       -> Catatan masukan dosen
├── dokumen fix/                         -> Luaran final & arsip resmi (Laporan PDF, PPTX, UTS, Esai, Poster UTS)
├── dokumen blum fix/                    -> Draf lama / belum final
├── Dokumentasi/                         -> Foto mentah & rekaman kegiatan (sebagian media besar di-ignore Git)
├── perencanaan dan analisis/           -> ANALISIS_KELAYAKAN_OPERASIONAL_RESMI_WEBSITE.md & CHECKLIST 14 Des
├── panduan simulasi/                    -> Skrip demo dosen, skrip Astacala, panduan kunjungan Ditmawa
├── bahan video tubes/                   -> Aset terkurasi video, suara AI ElevenLabs, & Video_Final_Tubes_KWN_Kelompok_1.mp4 (di-ignore Git)
└── Tubes website/
    └── web-donasi-transparan/           -> Sub-repo TERPISAH: AhmadGhazaliELFaruqiHsb/web-donasi-transparan (HEAD: bedfdcc)
```

> **Catatan untuk Rekan Tim yang Pull dari GitHub (`Kewarganegaraan_2026_solid`):**
> File video (`*.mp4`), audio (`*.mp3`, `*.aac`), subfolder `bahan video tubes/Voice ai narasi untuk video final/`, file poster mentah >20 MB, serta folder codebase `Tubes website/web-donasi-transparan/` **tidak ikut ter-push ke repo dokumen**. Codebase website diambil langsung dari repo `web-donasi-transparan`, sedangkan file video final (`~38,2 MB`) dibagikan lewat Google Drive / WhatsApp / YouTube / Instagram.

---

## 6. Sisa Pekerjaan Mendesak (Malam Ini 17 Des – Besok 18 Des 2026)

- [ ] **Publikasikan Video Final** (`bahan video tubes/Video_Final_Tubes_KWN_Kelompok_1.mp4`) ke **Instagram** (akun publik, rasio 16:9 penuh tanpa terpotong) dan/atau selesaikan verifikasi YouTube jika dipakai, wajib cantumkan: `@dcs.telkomuniversity @telkomuniversity #SDGS16# #kampusberdampak#` + tautan website live `https://peduli-kampus-donasi.netlify.app/`.
- [ ] **Cek Poster Kegiatan Proyek Sosial:** Pastikan apakah dosen menerima Poster UTS yang sudah ada atau harus dibuat versi Poster Kegiatan Akhir yang memuat dokumentasi sosialisasi + QR link web/video.
- [ ] **Sinkronkan Revisi Ringan PPTX & PDF (jika masih sempat sebelum submit):**
  - Koreksi NIM Muhammad Azhar Ismail di PDF Halaman 12 (`101032330061` -> `101032300061`).
  - Samakan `N=6` pada PPTX Slide 5 menjadi `N=5` (atau update sesuai total respons Form terbaru).
  - Tambahkan tautan publikasi video medsos + dokumentasi testimoni 3 mahasiswa umum + revisi klaim *"mengganti video"* menjadi *"Website Live + Video Kegiatan"*.
- [ ] **Commit & Push** file terbaru (`KONTEKS_UTAMA_PROYEK_KELOMPOK_1.md`, `PPTX`, dan `Laporan PDF` di `dokumen fix/`) ke `origin/main` agar seluruh anggota kelompok mendapat salinan identik.
- [ ] **Persiapan Presentasi Luring Besok (18 Des 2026):** Pastikan akun demo & koneksi untuk simulasi live `peduli-kampus-donasi.netlify.app` siap (lihat kredensial demo & alur 6 tab pada `panduan simulasi/PANDUAN_SIMULASI_LIVE_WEBSITE.md`), dengan penekanan terbesar pada **Keberlanjutan (bobot 70%)**.

---

## 7. Aturan Wajib untuk Rekan Tim & AI Agent Lain

1. **Jangan merombak arsitektur atau UI website tanpa membaca `Tubes website/web-donasi-transparan/docs/04-CATATAN-PERUBAHAN-UI-OPEN-COLLECTIVE.md`:** UI sudah sengaja diubah ke gaya terang *Open Collective*, istilah peran memakai *Pencatat Dana* & *Pemeriksa/Penyetuju*, dan Super Admin dibatasi agar tidak bisa mencairkan kas UKM.
2. **Jangan memasukkan screenshot kotor / data uji coba iseng ke dokumen:** Beberapa screenshot uji coba lama mengandung teks tidak formal; gunakan hanya aset bersih yang sudah masuk ke PPTX/PDF saat ini atau yang terdata di `bahan video tubes/DAFTAR_BAHAN_VIDEO.md`.
3. **Gunakan sumber data terverifikasi di file ini** untuk NIM, link form, DOI ResearchGate (`10.13140/RG.2.2.25792.49927`), angka survei ($N = 30$), dan hasil uji coba ($N = 5$). Jangan mengarang statistik tambahan di luar bukti terarsip.
