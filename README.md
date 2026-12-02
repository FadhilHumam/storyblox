<div align="center">

# Storyblox

**Dari ide cerita sampai bahan animasi Roblox Shorts.**

Ide → Voice-over → Timeline 9:16 → Kebutuhan produksi → Judul

Fantasi · Isekai · Romcom · Misteri supernatural

[Mulai pakai](#mulai-pakai) · [Pasang skill](#pasang-skill) · [Contoh prompt](#contoh-prompt) · [Isi paket](#isi-paket)

</div>

---

Storyblox adalah skill untuk membantu AI menulis cerita animasi Roblox Shorts berbahasa Indonesia. Gayanya santai, pembukanya langsung menarik, dan alurnya diperiksa supaya sebab-akibat serta twist-nya masuk akal.

Kamu bisa memilih ide, mengecek VO terlebih dahulu, mengeditnya, lalu meminta bahan animasinya. **Tidak perlu langsung membuat semuanya sekaligus.**

## Apa yang bisa dibuat?

| Kamu butuh… | Storyblox menyiapkan… |
|---|---|
| Ide cerita | Daftar bernomor dengan premis, konflik, dan arah cerita. |
| Voice-over / VO | Naskah siap dibacakan: satu narator, bahasa natural, dialog pendek. |
| Timeline | Urutan visual, acting, kamera vertikal, dan cue VO dalam tabel. |
| Kebutuhan produksi | Karakter, lokasi, properti, wajah, VFX, SFX, dan kontinuitas. |
| Judul YouTube | Tiga pilihan judul yang sesuai isi cerita. |
| Arahan animator | Prompt tambahan terpisah sesuai cara produksi yang kamu gunakan. |

## Mulai pakai

Setelah skill terpasang, buka chat baru dan tulis:

```text
Gunakan $storyblox. Berikan 5 ide fantasi romance dengan kemampuan unik dan plot twist yang masuk akal.
```

Lanjutkan sesuai tahap yang kamu mau:

1. **Pilih ide:** “No 2, buat VO dulu.”
2. **Periksa naskah:** “Kurangi dialognya, tambah romance sedikit.”
3. **Siapkan animasi:** “VO ini sudah kuedit. Buat timeline dan kebutuhan.”
4. **Siapkan upload:** “Buatkan 3 judul.”

Saat kamu meminta **VO dulu**, Storyblox hanya memberikan VO. Saat kamu meminta **buat lainya** setelah menyetujui VO, yang disiapkan adalah timeline dan kebutuhan produksi.

## Gaya penulisannya

- **Langsung ke kejadian.** Target pembuka sekitar tiga detik, tanpa pengantar panjang.
- **Satu narator memakai “gw”.** Percakapan pendek tanpa label pembicara di naskah siap baca.
- **Ringkas.** Target awal 1.000–1.499 karakter termasuk spasi; bisa kamu ubah.
- **Romance lewat tindakan.** Perhatian kecil, kebiasaan, pilihan tokoh, dan respons yang terasa berkembang.
- **Twist punya petunjuk.** Aturan sihir dan sebab-akibat harus mendukung pengungkapan.
- **Editmu jadi acuan.** VO yang sudah kamu edit serta pilihan karakter dipertahankan saat membuat bahan berikutnya.
- **Gerakan normal.** Timeline memberi ruang untuk aksi dan reaksi, bukan memaksa karakter melesat mengikuti VO.

Tema dan gaya tetap mengikuti permintaanmu. Kamu bisa meminta romance ringan, misteri, cerita dominan narasi, atau karakter posesif tanpa menjadikannya aturan untuk semua cerita.

## Pasang skill

### Codex

1. Klik **Code → Download ZIP** pada repo ini, lalu ekstrak.
2. Salin folder **`skills/storyblox`** ke folder skill Codex:

   ```text
   ~/.codex/skills/storyblox
   ```

   Di Windows, lokasi defaultnya:

   ```text
   C:\Users\<nama-user>\.codex\skills\storyblox
   ```

3. Pastikan susunannya seperti ini, tanpa folder ganda:

   ```text
   skills/
     storyblox/
       SKILL.md
       agents/
       references/
       scripts/
   ```

4. Mulai chat baru, lalu panggil **`$storyblox`**.

Jika Codex memakai lokasi konfigurasi khusus, gunakan folder skill di konfigurasi tersebut.

### AI lain

Jika aplikasinya mendukung `SKILL.md`, salin folder `skills/storyblox` ke lokasi skill yang didokumentasikan aplikasi itu.

Kalau tidak memiliki fitur skill, berikan folder ini sebagai konteks dan gunakan instruksi:

```text
Baca SKILL.md beserta referensi yang relevan di folder Storyblox. Gunakan panduannya untuk membantu menulis cerita Roblox Shorts. Ikuti permintaan dan edit terbaruku.
```

## Contoh prompt

**Minta VO terlebih dahulu**

```text
Gunakan $storyblox. Buat VO tentang cewek yang bisa melihat sumber kutukan, tetapi kutukan MC ternyata berasal dari sihirnya sendiri. Tambahkan romance sedikit. Maksimal 1.499 karakter, dominan narasi, jangan pakai label pembicara.
```

**Lanjut setelah VO diedit**

```text
Ini VO yang sudah kuedit. Pertahankan persis. Buat timeline 9:16 dan kebutuhan produksi dalam bagian terpisah. Gerakan harus normal; waktunya boleh sementara sampai rekaman VO tersedia.
```

**Minta judul saja**

```text
Buat 3 judul untuk cerita yang baru kita setujui. Tonjolkan premis atau akibatnya tanpa menjanjikan kejadian yang tidak ada di cerita.
```

**Minta tambahan untuk animator**

```text
Ini prompt animator yang sudah kupakai. Jangan ubah bagian awalnya. Tambahkan arahan kamera vertikal, tempo gerakan, dan VFX di bagian akhir. Aku merekam animasi secara manual di Roblox Studio. Pisahkan prompt tambahan dari kebutuhan produksi.
```

## Isi paket

| File | Kegunaan |
|---|---|
| [SKILL.md](skills/storyblox/SKILL.md) | Panduan utama dan pemilihan keluaran sesuai permintaan. |
| [Panduan gaya](skills/storyblox/references/style-guide.md) | Gaya VO, timeline, kebutuhan, dan judul. |
| [Logika cerita](skills/storyblox/references/story-logic.md) | Aturan sihir, sebab-akibat, informasi tokoh, dan kontinuitas. |
| [Catatan cerita](skills/storyblox/references/story-ledger.md) | Ringkasan cerita yang pernah dibahas dan ide yang belum dikembangkan. |
| [Serah terima animator](skills/storyblox/references/studio-handoff.md) | Arahan Studio, perekaman manual, serta penyesuaian VO. |
| [Penghitung VO](skills/storyblox/scripts/check_vo.py) | Mengecek panjang naskah tanpa menebak durasi audio. |

<details>
<summary><strong>Opsional: cek jumlah karakter VO</strong></summary>

Simpan hanya teks ucapan sebagai `vo.txt`, lalu jalankan dari folder repo:

```text
python skills/storyblox/scripts/check_vo.py vo.txt
```

Untuk batas yang berbeda:

```text
python skills/storyblox/scripts/check_vo.py vo.txt --max-chars 1200
```

Spasi dan baris baru ikut dihitung. Penghitung memeriksa panjang teks, bukan kualitas cerita atau durasi rekaman.

</details>

## Catatan penggunaan

Storyblox membantu menyiapkan bahan penulisan. Akses Studio, plugin, audio, dan akun tetap bergantung pada alat serta izin yang tersedia di aplikasi AI yang kamu gunakan.

Catatan cerita adalah snapshot **2 Desember 2026**, bukan bukti semua video sudah diunggah. Proyek dan edit terbarumu selalu menjadi acuan. Paket ini tidak memuat percakapan mentah, kredensial, email akun, daftar username viewer, atau media pribadi.

Struktur skill, penghitung karakter, dan dua contoh penggunaan sudah diperiksa. Ruang lingkup pemeriksaannya ada di [VALIDATION.md](VALIDATION.md).
