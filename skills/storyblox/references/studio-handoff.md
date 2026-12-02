# Serah terima bahan animasi

Ini panduan menulis brief/prompt, bukan izin otomatis untuk mengoperasikan Studio. Pelaksanaan mengikuti instruksi proyek dan tool yang benar-benar tersedia.

## Jalur produksi ditentukan proyek terbaru

- Roblox Studio + Shorts Cutscene dengan data cerita dari pipeline lain tetap menghasilkan gambar di Studio. Jika pengguna merekam manual, jangan mengalihkan pekerjaan menjadi render MP4 Remotion.
- Eclipse adalah jalur berbeda. Jangan menyisipkan instruksi Eclipse ke prompt Shorts Cutscene atau sebaliknya.
- Nama folder 'roblox-remotion' bukan bukti pengguna menginginkan render Remotion.
- Jika pengguna memberikan prompt dasar dan meminta tambahan saja, pertahankan isi dasar dan lampirkan tambahan terpisah. Jika meminta FULL, tampilkan seluruh dasar beserta tambahannya; jangan mengganti dengan ringkasan.
- Sebutkan secara terbuka jika tambahan memberi pengecualian terbatas pada aturan timing. Jangan mengklaim perilakunya sama persis jika memang ada pengecualian.
- Kebutuhan produksi dan prompt tambahan adalah artefak terpisah. Jika host membatasi jumlah block, kelompokkan pengiriman atau gunakan bagian terpisah yang tetap bisa disalin; jangan mencampur prompt tambahan ke kebutuhan tanpa permintaan.

## Gerak, aset, wajah, kamera

- Normalisasi tempo jalan/lari dan kontak properti terlebih dahulu. Pendekkan blocking atau bagi shot bila perlu, bukan membuat aktor melesat demi mengikuti VO.
- Periksa ketersediaan aset dan kecocokan lokasi terlebih dahulu. Jika diizinkan: world/aset yang ada → Toolbox untuk model → Marketplace untuk outfit/aksesori → buat sendiri jika tidak ada yang cocok.
- Properti foto yang diminta menggunakan screenshot adegan sebenarnya jika memungkinkan, bukan gambar generik yang mengubah isi cerita.
- Gunakan face, mouth cewek, mata, serta additions sesuai emosi dan koleksi yang benar-benar tersedia.
- Periksa 9:16 selama gerakan, bukan hanya posisi akhir: wajah, tanduk, tangan, properti, rambut, dinding, dan daun foreground.
- Variasikan sudut push-in; kamera tidak terus zoom dari posisi sama. Gerakan halus, cut tegas bila sesuai; bukan Constant untuk gerak badan/kamera.

## VFX yang bisa direkam

- VFX mengikuti kejadian: kaki menapak/mengerem, semak bergerak, atau identitas terungkap. Ukuran, posisi, arah, dan durasi harus terbaca tanpa menutupi wajah.
- EasyVFX/VFX Studio hanya disebut digunakan setelah diperiksa tersedia dan memang digunakan. Jangan memasang plugin lain tanpa instruksi.
- Efek harus terlihat pada preview/playback yang akan direkam. Aset berhasil dimasukkan atau terlihat pada sheet belum membuktikan efek berjalan di Studio.
- Jika proyek mewajibkan Edit mode, pertahankan larangan Play/Run Studio. Playback internal plugin bukan simulasi Play/Run. Jangan mengarang API untuk menyiasati keterbatasan.

## Penyesuaian VO manual

- Tambah ruang hanya pada aksi/reveal/reaksi terpilih yang membutuhkannya. Gunakan jeda alami terlebih dahulu. Jangan memotong semua kalimat atau mengubah satu kata VO.
- Jika pengguna yang akan mengedit audio, pertahankan audio asli dan berikan peta edit; jangan diam-diam membuat audio retime.
- Tanpa file audio, berikan cue kalimat dan nyatakan angka belum diverifikasi. Detik storyboard bukan timestamp audio asli.
- Format laporan: waktu VO asli | cue kalimat | split/geser/pangkas hening | durasi | waktu animasi final | alasan. Jelaskan apakah waktu final sudah memperhitungkan jeda sebelumnya.
- Jika animasi lebih panjang dan soundtrack masih versi asli, jelaskan bahwa sinkronisasi akhir memerlukan edit manual. Jangan mengklaim cukup meletakkannya di frame 0 lalu seluruhnya sudah sinkron.
- Jika diminta dalam serah terima, simpan petunjuk di VO_EDIT_MAP.md dan koreksi cara sinkronisasi dalam RECORD.md.

## Batas klaim

Durasi rancangan bukan durasi terukur. Screenshot bukan verifikasi kecepatan. Data keyframe bukan bukti playback native. Model yang disarankan bukan model yang telah ditemukan. Jangan mengklaim publish, save, plugin, atau akun sudah disentuh tanpa melakukan dan memverifikasinya.
