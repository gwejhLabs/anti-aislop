# Skill logo

Logo yang bagus tetap terbaca sebagai favicon 16 piksel, dicetak satu warna, dan dilihat sekilas. Kalau bentuknya hanya bagus sebagai gambar besar penuh gradasi, itu ilustrasi, bukan logo.

## Urutan kerja

1. **Brief satu kalimat.** Nama persis, bidang, dan tempat tersulit logo dipakai: tab browser, foto profil, papan nama, atau bordir.
2. **Satu ide bentuk.** Huruf pertama, benda dari nama, atau ruang negatif di antara dua bentuk. Satu ide, bukan tiga simbol ditumpuk.
3. **Monokrom dulu.** Gambar hitam di atas putih. Bentuk yang butuh warna untuk dimengerti akan gagal di stempel, fotokopi, dan mode gelap.
4. **Geometri bersih.** Garis lurus, lengkung dari lingkaran, ketebalan konsisten. Hindari detail lebih kecil dari seperduabelas lebar tanda.
5. **Uji kecil.** Render 16, 32, dan 64 piksel. Yang hilang di 16 piksel memang tidak ada.
6. **Warna sesudah bentuk.** Satu warna utama, satu pendamping bila perlu. Periksa kontras di latar terang dan gelap, dan simulasi buta warna.
7. **Tipografi terpisah.** Wordmark memakai font berlisensi jelas; huruf di tanda digambar sebagai vektor, bukan teks hidup.
8. **Varian.** Penuh warna, satu warna, terbalik untuk latar gelap, tanda saja, dan lockup horizontal.
9. **Ekspor.** Master SVG, PNG transparan beberapa ukuran, favicon, dan ikon aplikasi. Nama berkas menyebut varian dan ukuran.

## Contoh: R simple

Tanda huruf R ungu polos di latar gelap, satu bentuk geometris tanpa sirkuit dan tanpa gradasi. Berkasnya di [examples/logo-r.svg](../examples/logo-r.svg).
Ia lulus uji kecil karena siluetnya satu huruf tebal.
Versi sirkuit dan gradasi cyan terlihat ramai dan gagal sebagai foto profil kecil.

## Prompt logo

Lihat [prompts/logo.md](../prompts/logo.md). Intinya: minta bentuk vektor sederhana satu warna dulu, larang gradasi, bayangan, mockup, dan teks kecil. Gambar hasil generate adalah sketsa; master akhir digambar ulang sebagai vektor bersih.

## Checklist anti AI-slop visual

- [ ] Terbaca di 16 piksel.
- [ ] Masuk akal dalam hitam-putih.
- [ ] Satu ide bentuk, bisa dijelaskan dalam satu kalimat.
- [ ] Tidak memakai trop generik: daun di huruf, sirkuit di mana-mana, gradasi ungu-biru tanpa alasan, perisai, bola dunia.
- [ ] Tidak mirip merek terkenal di bidang yang sama.
- [ ] Ruang kosong di sekeliling tanda ditetapkan, ukuran minimum ditulis.
- [ ] Font dan warna berlisensi jelas, nilai warna dicatat.
- [ ] Master SVG ada; PNG hanya turunan.
