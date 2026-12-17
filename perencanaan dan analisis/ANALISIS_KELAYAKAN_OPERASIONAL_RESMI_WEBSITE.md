# Analisis Kelayakan Operasional Resmi Website Peduli Kampus (Arsitektur Netlify, Skalabilitas, Keamanan Data & Strategi Adopsi Ditmawa / UKM)

**Tanggal Analisis:** 14 Desember 2026  
**Objek Audit:** `https://peduli-kampus-donasi.netlify.app` (`Tubes website/web-donasi-transparan`, commit `35189a2`)  
**Konteks Penawaran:** Rencana penawaran resmi kepada Organisasi Mahasiswa / UKM serta Direktorat Kemahasiswaan (**Ditmawa / Kemahasiswaan**) sesuai arahan Dr. Epin Saepudin, M.Pd.

---

## Ringkasan Eksekutif (Jawaban Jujur & Tegas)

| Pertanyaan Utama | Status Saat Ini | Penjelasan Singkat |
| :--- | :---: | :--- |
| **Apakah siap untuk *Pilot Project* & Demo Resmi ke 1–3 UKM + Ditmawa?** | ✅ **Siap** | Sistem keamanan inti, isolasi data antar-UKM, 2FA TOTP, enkripsi kontak, validasi file, dan database PostgreSQL cloud sudah aktif 24/7. |
| **Apakah langsung layak untuk Operasional Penuh Skala Seluruh Kampus selamanya di akun gratis Netlify?** | ⚠️ **Belum (Perlu 4 Tahap Peningkatan)** | Bukan karena arsitektur aplikasinya buruk, melainkan karena batas paket **Netlify Free (300 kredit/bulan)**, *rate limiter* in-memory di serverless, akun masih atas nama pribadi mahasiswa, dan perlunya audit IT kampus (mis. Direktorat PuTI). |
| **Mengapa Ditmawa & UKM mau memakai website buatan mahasiswa?** | 💡 **Strategi Hibah & *Zero Lock-In*** | Kuncinya bukan memaksa kampus mempercayai akun pribadi mahasiswa, melainkan menawarkan sistem sebagai ***Pilot Project* + Hibah Kode Terbuka** yang siap dimigrasikan ke server/domain resmi kampus (`*.telkomuniversity.ac.id`) serta memberi manfaat administrasi langsung bagi UKM & Ditmawa. |

---

## 1. Analisis Keamanan Arsitektur Netlify Saat Ini

### A. Fondasi Keamanan yang Sudah Kuat di Kode
Berdasarkan audit langsung terhadap source code di `Tubes website/web-donasi-transparan/src/`:
1. **Autentikasi & Perlindungan Kata Sandi (`src/lib/security/crypto.ts` & `totp.ts`):**
   - Kata sandi di-hash dengan **Scrypt** (`N=32768, r=8, p=1`, salt acak 16 byte, key 64 byte, verifikasi `timingSafeEqual`).
   - Seluruh akun pengelola **wajib 2FA TOTP standar RFC 6238** (kompatibel Google Authenticator / Authy / Microsoft Authenticator).
   - Sesi cookie menggunakan token acak 256-bit yang di-hash `SHA-256` di database dengan flag `HttpOnly`, `Secure` (produksi), `SameSite=Strict`, serta **instant session revocation** bila akun dinonaktifkan.
2. **Privasi Data Pribadi / PII (`AES-256-GCM`):**
   - Kontak donatur (`donorContactEnc`), nomor WhatsApp Ketua & Bendahara pada pendaftaran UKM (`chairPhoneEnc`, `treasurerPhoneEnc`), dan secret 2FA (`mfaSecretEnc`) dienkripsi dengan **AES-256-GCM** (IV acak 12 byte + Auth Tag 16 byte) dan tidak pernah dikirim melalui endpoint publik.
3. **Penguncian Dokumen Sensitif (`src/lib/security/upload.ts` & `/api/files/[filename]`):**
   - Setiap unggahan wajib lolos pemeriksaan **Magic Bytes** (bukan sekadar ekstensi file) khusus JPG, PNG, WebP, atau PDF maksimal **5 MB**, lalu disimpan dengan nama acak UUID.
   - Berkas sensitif organisasi seperti SK Kepengurusan, KTM Ketua, KTM Bendahara, dan Buku Tabungan diberi awalan `priv_*` dan **diblokir `403 Forbidden`** oleh `/api/files/[filename]` untuk siapa pun selain sesi `SUPER_ADMIN` yang terautentikasi.
4. **Header Keamanan Web (`next.config.ts`):**
   - Sudah menerapkan `Content-Security-Policy` ketat (`default-src 'self'`, `frame-ancestors 'none'`, `object-src 'none'`), `Strict-Transport-Security`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, dan `poweredByHeader: false`.
5. **Integritas Keuangan & Isolasi Tata Kelola (`src/lib/db/ledger.ts`, `auth.ts`, & `/api/admin/**`):**
   - Menggunakan Prisma ORM (*parameterized queries*) + validasi Zod.
   - Buku kas publik bersifat *append-only* dengan rantai hash `SHA-256` dan pengecekan saldo anti-negatif.
   - **Isolasi Multi-UKM (`assertOrgAccess`):** Bendahara & Ketua suatu UKM ditolak `403` jika mencoba menyentuh data UKM lain.
   - **Otonomi Kas UKM:** Penyetujuan pemasukan manual & pencairan kas harian hanya bisa dilakukan oleh Bendahara & Ketua UKM yang bersangkutan; **Super Admin (Ditmawa/Kampus) tidak bisa menyetujui atau mencairkan dana UKM**, sehingga tidak ada celah sentralisasi berlebihan.
   - **Uji Keamanan Otomatis (`scripts/test-security.mjs`):** 17/17 pengujian keamanan di URL live Netlify lulus (termasuk penolakan webhook palsu `403`, dokumen `priv_*` tanpa login `403`, endpoint admin tanpa sesi `401`, *path traversal* `400`, dan bot *honeypot* `400`).

### B. 4 Celah Nyata yang Wajib Dibenahi Sebelum Operasional Resmi Penuh
1. **Rate Limiter Masih Bersifat *In-Memory* (`src/lib/security/rate-limit.ts`):**
   - Fungsi `checkRateLimit()` menyimpan hitungan permintaan di `new Map()` pada memori proses Node.js. Pada arsitektur serverless Netlify yang dapat menjalankan beberapa instans sekaligus (*cold start* / paralel), memori antar-instans **tidak saling berbagi**, sehingga perlindungan *anti brute-force* & *anti-spam* dapat melemah saat serangan datang dari banyak koneksi.
   - **Solusi sebelum operasional luas:** Pasangkan **Cloudflare WAF Rate Limiting** di depan domain resmi, atau ganti penyimpanan rate limit ke **Redis (misal Upstash Redis)** yang terpusat.
2. **Mode Demo & Lingkungan Produksi (`ALLOW_DEMO_2FA_HELPER` & Kunci Rahasia):**
   - Sebelum menerima data asli mahasiswa/UKM, variabel `ALLOW_DEMO_2FA_HELPER` **wajib dihapus** di Netlify, seluruh akun demo di `bootstrap.ts` dinonaktifkan, **Cloudflare Turnstile (`TURNSTILE_SECRET_KEY`)** diaktifkan agar form publik tidak hanya mengandalkan *honeypot*, serta memastikan `APP_ENCRYPTION_KEY` dan `SESSION_SECRET` produksi terpasang dengan nilai unik (tidak pernah memakai nilai fallback lokal di `crypto.ts`).
3. **Kepemilikan Akun & Domain Masih di Pihak Mahasiswa:**
   - Saat ini aplikasi berjalan di akun Netlify pribadi mahasiswa (`peduli-kampus-donasi.netlify.app`), bukan di akun/infrastruktur resmi institusi (`*.telkomuniversity.ac.id`). Untuk kepatuhan tata kelola data dan **UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP)**, akun cloud, database, serta kunci enkripsi harus berada di bawah kendali resmi pihak kampus/lembaga pengelola.
4. **Belum Ada Jadwal Backup Database Otomatis & Audit IT Independen:**
   - Sebelum dipakai resmi jangka panjang, perlu jadwal *automated daily backup* PostgreSQL yang teruji *restore*-nya serta uji penetrasi (*pentest*) oleh unit IT kampus (mis. Direktorat PuTI Telkom University).

---

## 2. Skalabilitas & Risiko Server *Down* Jika Banyak Pengguna

### Bagaimana Cara Kerja Netlify Menghadapi Trafik Tinggi?
- **Lapisan CDN & Serverless:** Halaman statis, aset JS/CSS, dan eksekusi API Next.js berjalan di atas infrastruktur **Netlify Edge CDN & Serverless Functions**, yang otomatis menskalakan jumlah *worker* ketika terjadi lonjakan pengunjung. Untuk pemakaian normal puluhan hingga ratusan pengguna bersamaan di lingkungan kampus, server tidak mudah *crash* karena beban CPU tunggal.

### 2 Risiko Nyata Penyebab Situs Terhenti (*Down* / Lambat)
1. **Batas Kuota Paket Gratis Netlify (300 Kredit/Bulan):**
   - Paket **Netlify Free** memiliki batas keras **300 kredit per bulan** (tanpa biaya otomatis; jika habis, situs otomatis dihentikan sementara dengan pesan *"Site not available"* sampai siklus tagihan bulan berikutnya reset).
   - Tarif pemakaian kredit di paket Free meliputi:
     - **Bandwidth:** 20 kredit per GB (~15 GB jika hanya bandwidth)
     - **Production Deploy:** 15 kredit per deploy sukses
     - **Compute Functions & Netlify DB:** 10 kredit per GB-hour (+ 20 kredit/GB database outbound bandwidth)
     - **Web Requests:** 2 kredit per 10.000 permintaan
   - **Skenario risiko:** Jika ada kampanye bencana viral dan ribuan orang membuka gambar bukti nota berukuran besar (maks. 5 MB/file) berkali-kali dalam satu minggu, jatah 300 kredit bisa habis dan situs berhenti sementara sampai upgrade ke paket berbayar (**Personal \$9/bulan** atau **Pro \$20/bulan**) atau dipindahkan ke VPS/server kampus.
2. **Seluruh Halaman Publik Memakai `export const dynamic = "force-dynamic"`:**
   - Halaman `/`, `/transparansi`, `/transparansi/lpj`, `/program/[slug]`, dan `/tentang` saat ini dirender dinamis di setiap kunjungan dan langsung menjalankan query Prisma ke PostgreSQL (`src/lib/db/prisma.ts`).
   - Jika ribuan orang menekan *refresh* bersamaan, beban langsung menghantam koneksi database PostgreSQL (*compute* & *connection pool*). Untuk skala besar, halaman publik sebaiknya memakai *short-lived caching* (misal **ISR `revalidate = 15` atau `30` detik** atau cache CDN `Cache-Control: s-maxage=15, stale-while-revalidate=60`) supaya lonjakan pembaca dilayani langsung oleh CDN tanpa menembak database setiap milidetik.

---

## 3. Di Mana Data Disimpan & Apakah Cukup untuk Beroperasi 24/7 Selamanya?

### A. Peta Penyimpanan Data Aktual Saat Ini
1. **Data Terstruktur — Netlify Database (PostgreSQL Managed via `NETLIFY_DB_URL`):**
   - Menyimpan 9 tabel relasional (`Organization`, `UkmRegistration`, `User`, `Session`, `Campaign`, `Donation`, `Disbursement`, `LedgerEntry`, `AuditLog`).
   - Sifatnya transaksional penuh (*ACID compliant*) dan persisten (**tidak hilang** saat website di-deploy ulang atau server *restart*).
2. **Berkas Dokumen & Pengaturan — Netlify Blobs (`src/lib/security/upload.ts` & `settings.ts`):**
   - Menyimpan seluruh foto/PDF bukti transfer, struk nota penyaluran, dokumentasi kegiatan, tanda terima gateway, serta dokumen privat `priv_*` (SK, KTM, Buku Tabungan) di store **`peduli-kampus-uploads`** (maks. 5 MB per file), serta profil platform di store **`peduli-kampus-settings`**.
   - Catatan ukuran file di `upload.ts`: sudah dibatasi **maksimal 5 MB** per unggahan agar penyimpanan tidak cepat membengkak.

### B. Penilaian Jujur: Apakah Cukup Besar & Bisa Beroperasi 24/7 Selamanya?
- **Untuk operasional *pilot* / 1–3 UKM / ratusan transaksi per bulan:** **YA, sangat stabil 24/7.** Data tersimpan permanen di cloud PostgreSQL + Netlify Blobs dan tidak tergantung laptop mahasiswa.
- **Untuk beroperasi "selamanya" di seluruh kampus pada paket Free milik pribadi mahasiswa:** **TIDAK DISARANKAN.** Ketergantungan pada paket gratis memiliki risiko limit 300 kredit bulanan, perubahan kebijakan vendor pihak ketiga, serta risiko akun terbengkalai ketika pembuatnya lulus kuliah.
- **Nilai Tambah Portabilitas Tinggi:** Karena website dibangun dengan standar **Next.js + PostgreSQL + Object Storage** (dan di `upload.ts` sudah tersedia adaptor **Supabase Storage** maupun **Local Disk / VPS** selain Netlify Blobs), seluruh aplikasi dan datanya **dapat dipindahkan ke server internal Telkom University atau cloud kampus kapan saja tanpa menulis ulang kode aplikasi**.

---

## 4. Apa yang Membuat UKM dan Pihak Kampus (Ditmawa) Setuju Memakai Website Buatan Mahasiswa?

Jika kita memosisikan diri sebagai pejabat **Ditmawa / Direktorat PuTI** atau **Ketua UKM**, penolakan biasanya muncul karena 3 keraguan wajar:
1. *"Bagaimana kalau mahasiswanya lulus nanti, siapa yang tanggung jawab merawat website?"* (*bus factor*)
2. *"Website ini menyimpan SK, foto KTM, nomor WhatsApp, dan rekening UKM—bagaimana tanggung jawab hukum & keamanan datanya jika di-hosting mahasiswa?"*
3. *"Apakah UKM tidak tambah repot atau terkena potongan biaya lagi?"*

Agar Ditmawa dan UKM **setuju secara rasional**, berikut **5 poin nilai jual & pendekatan penawaran resmi** yang paling meyakinkan:

1. **Tawarkan sebagai *Pilot Project* + Hibah Sistem Terbuka ke Kampus (Bukan Memaksa Pakai Server Pribadi):**
   - Posisikan Kelompok 1 bukan meminta Ditmawa "mempercayakan data sensitif seluruh kampus ke akun Netlify pribadi mahasiswa", melainkan:
     - **Tahap Uji Coba (*Pilot*):** Dipakai terbatas untuk 1–3 UKM sosial sukarela atau program simulasi guna menguji manfaatnya.
     - **Tahap Adopsi Resmi:** Apabila Ditmawa setuju mengadopsi, **seluruh kode sumber, skema database PostgreSQL, dan dokumentasi (`docs/`) siap diserahkan/dihibahkan ke unit IT kampus (Direktorat PuTI / Ditmawa)** agar dijalankan di infrastruktur dan domain resmi kampus (`*.telkomuniversity.ac.id`).

2. **Keuntungan Nyata bagi Ditmawa / Kemahasiswaan (Mengurangi Beban Pengawasan, Bukan Menambah):**
   - Ditmawa mendapatkan **Dashboard Pengawas (`Super Admin`)** untuk memvalidasi SK Kepengurusan & keaslian rekening resmi UKM di gerbang awal (`Verifikasi UKM Baru`) serta memantau `Audit Log Keamanan` lintas UKM.
   - **Ditmawa tidak terbebani persetujuan transaksi harian UKM** karena persetujuan kas masuk/keluar tetap dikunci eksklusif milik **Bendahara & Ketua UKM** terkait—sehingga otonomi dan tanggung jawab UKM tetap utuh.
   - Memudahkan Ditmawa mengecek laporan pertanggungjawaban dana sosial kemahasiswaan secara *real-time* (tersedia ekspor CSV dan LPJ PDF terstandar).

3. **Keuntungan Nyata bagi UKM (Hemat Waktu Administrasi & Tanpa Wajib Biaya Tambahan):**
   - Pengurus UKM tidak perlu lagi membuat laporan manual berulang kali di Excel/Canva setiap minggu: cukup mencatat pemasukan/pengeluaran + foto nota sekali, sistem otomatis menyediakan **halaman penggalangan dana, kuitansi ber-QR untuk donatur, grafik kas terbuka, dan dokumen LPJ PDF siap cetak**.
   - **Fleksibel tanpa memaksa QRIS berbayar:** Jika UKM ingin menerima donasi tanpa potongan sama sekali (`Rp 0` biaya admin), UKM cukup memakai jalur **Transfer Manual langsung ke rekening bank resmi UKM** dan Donasi Tunai/Offline.

4. **Arsitektur *Data Minimization* & Perlindungan Privasi yang Sudah Terpasang:**
   - Website **tidak pernah menyimpan nomor kartu debit/kredit, CVV, maupun PIN** donatur.
   - Donatur dapat menyumbang sebagai **Anonim**, kontak pribadi dienkripsi **AES-256-GCM** dan tidak pernah bocor ke API publik, dan berkas privat UKM (`SK`, `KTM`, `Buku Tabungan`) terkunci `403 Forbidden` khusus pengawas terverifikasi 2FA.

5. **Kesiapan Teknis yang Terukur & Terdokumentasi Rapi:**
   - Berbeda dari proyek mahasiswa biasa yang hanya berupa *mockup* statis atau prototipe tanpa pengamanan, proyek ini sudah memiliki dokumentasi arsitektur, katalog API, standar keamanan (OWASP/2FA/Anti-IDOR), serta skrip pengujian keamanan otomatis (`docs/01`–`04` & `DEPLOYMENT_SECURITY.md`) yang siap diaudit oleh tim IT kampus kapan saja.

---

## 5. Peta Jalan (*Roadmap*) Penawaran Resmi 3 Fase

| Fase | Target Pengguna & Infrastruktur | Langkah Konkret |
| :--- | :--- | :--- |
| **Fase 1 — *Pilot Project* Terkontrol** *(Saat Ini / Pasca-UAS)* | 1–3 UKM mitra + demo ke Ditmawa di `peduli-kampus-donasi.netlify.app` | Uji coba dengan data simulasi atau penggalangan dana percontohan; matikan `ALLOW_DEMO_2FA_HELPER` saat memakai data pengurus asli; kumpulkan masukan UX dari UKM. |
| **Fase 2 — *Hardening* & Audit IT Kampus** *(Sebelum SK Resmi Ditmawa)* | Peninjauan oleh Tim IT Kampus (PuTI) & Ditmawa | Migrasikan repo, database PostgreSQL, dan penyimpanan berkas ke akun/VPS/cloud resmi kampus dengan domain `*.telkomuniversity.ac.id`; aktifkan Cloudflare WAF + Turnstile + Redis rate-limit + ISR cache + automated DB backup; lakukan *pentest* internal kampus. |
| **Fase 3 — Operasional Resmi Lintas UKM** *(Berkelanjutan 24/7)* | Seluruh UKM/Ormawa penggalang dana sosial di bawah supervisi Ditmawa | Ditmawa bertindak sebagai `Super Admin` resmi yang memverifikasi SK & rekening organisasi; organisasi aktif menjalankan kampanye transparan sepanjang kepengurusan lintas generasi. |
