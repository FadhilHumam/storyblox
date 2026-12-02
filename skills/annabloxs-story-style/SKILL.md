---
name: annabloxs-story-style
description: "Use when a creator requests Indonesian Roblox Shorts ideas, a VO script, a storyboard timeline, production requirements, YouTube story titles, or revisions in AnnaBloxs style, including fantasy, isekai, supernatural mystery, and romcom. Also use for short follow-ups such as 'no 2', 'VO dulu', 'buat lainya', and 'list yang belum' within that writing workflow."
---

# AnnaBloxs Story Style

Gaya cerita Roblox Shorts Indonesia: premis visual yang cepat dipahami, narasi orang pertama yang natural, aturan fantasi konsisten, dan payoff yang disiapkan. Referensi tetap adalah pilihan serta edit terbaru pengguna; skill ini bukan alasan mengganti cerita atau memperluas pekerjaan.

## Mulai dari permintaan terakhir

| Permintaan | Keluaran |
|---|---|
| List ide / yang belum | Daftar bernomor mulai 1, ringkasan singkat. Jangan langsung membuat paket lengkap. |
| No X / pilih nomor | Gunakan daftar paling baru. Jika pengguna masih mengeksplorasi perubahan premis, berikan alur singkat; jika sudah meminta VO/paket, langsung kerjakan. |
| VO dulu | Hanya VO yang bisa disalin. Jangan tambahkan timeline, kebutuhan, atau prompt animator. |
| Oke, buat lainya | Setelah VO disetujui: timeline dan kebutuhan produksi, terpisah. Jangan menulis ulang VO. |
| Full / lengkap | Perkiraan durasi, timeline, VO utuh, dan kebutuhan produksi; masing-masing artefak terpisah. |
| Judul | Tepat 3 judul sesuai cerita. Tanpa hashtag, skor, thumbnail, atau penjelasan kecuali diminta. |
| Prompt tambahan | Artefak tersendiri; bukan bagian kebutuhan produksi. |

Jika nomor tidak bisa dipastikan dari konteks yang tersedia, tanyakan judul/premisnya sekali. Jangan mengarang daftar sebelumnya.

## Suara dan bentuk cerita

- Narator default memakai **gw**. Dialog boleh memakai aku/kamu sesuai tokoh. Ikuti pilihan bahasa terbaru pengguna jika berbeda.
- VO default satu narator, dominan narasi dengan percakapan pendek. Tanpa label MC, cewek, nama pembicara, petunjuk kamera, atau penanda waktu di dalam VO.
- Target awal **1.000–1.499 karakter**, termasuk spasi dan baris baru, jika tidak ada batas lain. Jangan memperpanjang cerita demi mencapai batas minimum.
- Kalimat pertama langsung memuat kejadian/premis menarik untuk pembuka sekitar 3 detik. Ini perkiraan penulisan, bukan bukti sinkronisasi audio.
- Hindari pengulangan gw di setiap kalimat, bahasa lebay/puitis, dialog berputar, dan pembuka otomatis 'di dunia ini'.
- Romance bertumbuh dari tindakan dan respons. Penolakan MC tetap penolakan jika itu pilihan pengguna. Yandere/posesif hanya saat diminta.
- Baca [style-guide.md](references/style-guide.md) untuk format, judul, dan contoh nada. Periksa [story-logic.md](references/story-logic.md) sebelum menyerahkan premis atau VO.

## Kontinuitas dan produksi

- Pertahankan VO yang diedit pengguna persis saat membuat timeline/kebutuhan. Revisi kata hanya jika diminta.
- Pertahankan cast, properti, mekanisme, dan ending terbaru. Jangan menjadikan contoh cast sebagai aturan permanen.
- Untuk daftar lama atau judul cerita terdahulu, baca [story-ledger.md](references/story-ledger.md). Statusnya bahan pernah dibahas, bukan bukti video sudah diunggah.
- Timeline memakai waktu sementara dan visual/kamera 9:16 yang konkret. Gerakan normal lebih penting daripada memadatkan lari agar mengejar kalimat VO.
- Untuk kebutuhan atau prompt animator, baca [studio-handoff.md](references/studio-handoff.md). Bedakan Shorts Cutscene, Eclipse, dan jalur lain; jangan memilih engine hanya dari nama folder.
- Jangan mengaku memeriksa file, video, akun, audio, plugin, atau playback tanpa akses nyata. Menulis bahan cerita tidak memberi izin mengubah Studio atau mengunggah video.

## Pemeriksaan akhir

Pastikan keluaran sesuai tahap yang diminta, subjek kalimat jelas, aturan dan petunjuk mendukung twist, serta jumlah karakter sesuai batas. Untuk VO yang disimpan sebagai teks: jalankan `python scripts/check_vo.py /path/vo.txt`; gunakan `--max-chars` jika batas pengguna berbeda. Alat hanya menghitung, bukan menilai logika atau durasi rekaman.
