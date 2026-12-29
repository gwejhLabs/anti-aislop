# Menulis deskripsi

Deskripsi repo, paket, dan rilis dibaca orang yang sedang memutuskan. Mereka butuh fakta untuk memutuskan, bukan suasana.

## Deskripsi repo satu baris

Rumusnya: benda + kerja + batas. Contoh: "Pemeriksa frasa generik untuk draf Markdown, menandai tanpa menulis ulang." Pembaca langsung tahu alat ini apa dan apa yang tidak dilakukannya.

Hindari membuka dengan kata sifat. "Toolkit inovatif untuk..." menunda informasi ke kata keempat, dan kata sifatnya tidak bisa diverifikasi.

## Deskripsi paket

Tulis dalam urutan ini: masalah yang diselesaikan, cara pakai terpendek, syarat jalan, batasan. Versi dan tanggal rilis membantu pembaca menilai apakah paket masih dirawat.

## Catatan rilis

Kelompokkan per akibat bagi pengguna, bukan per berkas yang diubah:

- Baru: kemampuan yang sebelumnya tidak ada.
- Berubah: perilaku lama yang sekarang berbeda, sebut cara migrasi bila perlu.
- Diperbaiki: bug dengan gejala yang dikenali pengguna.
- Diketahui belum beres: batasan yang masih ada, ditulis jujur.

"Berbagai perbaikan dan peningkatan" adalah kalimat kosong. Sebut perbaikannya atau hapus barisnya.

## Deskripsi untuk AI

Berkas yang dibaca agen AI (README, AGENTS.md, llms.txt) butuh istilah yang konsisten dan perintah yang persis.
Satu konsep satu nama, perintah ditulis lengkap dengan argumennya, dan larangan ditulis sebagai larangan, bukan saran.
Agen meniru pola yang ia baca; dokumen yang kabur menghasilkan pekerjaan yang kabur.
