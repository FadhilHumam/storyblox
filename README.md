# AnnaBloxs Story Style

Skill untuk membuat ide, VO, timeline 9:16, judul YouTube, dan kebutuhan produksi animasi Roblox Shorts berbahasa Indonesia dengan gaya AnnaBloxs.

Nama skill: **`annabloxs-story-style`**. Cocok untuk romcom, fantasi, isekai, kemampuan supernatural, dan misteri sesuai permintaan. Ini panduan penulisan, bukan jaminan video viral atau akses ke YouTube/Roblox Studio.

## Yang dipertahankan

- Hook langsung ke kejadian, target pembuka sekitar tiga detik.
- VO satu narator memakai **gw**, percakapan singkat, tanpa label pembicara.
- Target default **1.000–1.499 karakter**, dapat diganti pengguna.
- Timeline, VO, kebutuhan produksi, dan prompt tambahan dipisahkan.
- Tiga judul saat diminta judul.
- Pemeriksaan aturan sihir, sebab-akibat, petunjuk twist, dan kontinuitas gerakan/properti.
- Cast dan edit terbaru pengguna mengalahkan contoh atau snapshot lama.
- Arahan animasi di Studio, perekaman manual, dan penyesuaian VO mengikuti pipeline proyek yang sebenarnya.

## Instalasi

Salin folder `skills/annabloxs-story-style` ke folder skill pribadi aplikasi AI yang mendukung `SKILL.md`.

Untuk Codex, folder defaultnya `~/.codex/skills/annabloxs-story-style` (di Windows biasanya `%USERPROFILE%\.codex\skills\annabloxs-story-style`). Mulai sesi baru agar skill ditemukan. Jika menggunakan direktori konfigurasi khusus, gunakan folder skill di konfigurasi tersebut.

Untuk aplikasi AI lain, gunakan lokasi skill yang didokumentasikan aplikasi itu. Jangan menganggap semua aplikasi otomatis memakai folder Codex.

## Contoh pemakaian

```text
Gunakan $annabloxs-story-style. List ide fantasi romance dengan kemampuan unik.
```

```text
No 2, buat VO dulu. Maksimal 1.499 karakter, romance sedikit, jangan terlalu banyak dialog.
```

```text
VO ini sudah kuedit. Buat timeline dan kebutuhan produksi, jangan ubah VO atau model karakter yang kupilih.
```

```text
Buat 3 judul untuk cerita yang baru kita setujui.
```

Jika aplikasi tidak memiliki mekanisme skill, minta AI membaca `SKILL.md` dan referensi yang dirujuk sebelum mengerjakan. Ini pemuatan instruksi manual, bukan instalasi otomatis.

## Struktur

```text
skills/annabloxs-story-style/
  SKILL.md
  agents/openai.yaml
  references/style-guide.md
  references/story-logic.md
  references/story-ledger.md
  references/studio-handoff.md
  scripts/check_vo.py
```

## Pemeriksaan panjang VO

Simpan hanya teks ucapan sebagai file UTF-8, lalu:

```text
python skills/annabloxs-story-style/scripts/check_vo.py vo.txt
```

Spasi dan newline dihitung. Batas dapat diubah dengan `--max-chars 1200`. Penghitung tidak mengukur durasi rekaman atau membuktikan logika cerita.

Ringkasan cerita adalah snapshot 2 Desember 2026. Tidak ada percakapan mentah, token, email akun, username viewer, file media pribadi, atau data analitik channel di paket ini. Jangan menganggap daftar bahan sebagai bukti video sudah diunggah.

## Validasi

Struktur skill diperiksa dengan validator skill Codex. Penghitung diuji pada batas 1.499/1.500 karakter, Unicode dan newline, serta batas yang diganti pengguna. Dua skenario penggunaan juga diperiksa secara independen: VO kutukan dengan romance, serta timeline/kebutuhan untuk pengawal raja iblis.

Lihat [VALIDATION.md](VALIDATION.md) untuk ruang lingkup dan batas pemeriksaan. Hasil ini bukan jaminan kualitas semua cerita atau verifikasi animasi Studio.
