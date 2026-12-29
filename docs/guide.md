# Panduan anti AI-slop

AI-slop bukan soal teks dibuat mesin atau manusia. Slop adalah teks yang terdengar selesai padahal belum mengatakan apa-apa: klaim besar tanpa bukti, kata sifat bertumpuk, dan struktur yang sama untuk semua topik.

## Markdown dan README

Baris pertama menjawab tiga hal: ini apa, untuk siapa, dan apa yang bisa dilakukan pembaca sesudahnya. Contoh perintah yang bisa disalin lebih berharga daripada daftar fitur.

Tulis batasan di dekat klaimnya. Jika sebuah fitur hanya jalan di Linux, katakan di paragraf yang sama, bukan di catatan kaki tiga halaman kemudian.

Angka butuh pembanding. "Build 263 ms" belum berarti apa-apa sampai pembaca tahu mesinnya, beban kerjanya, dan angka sebelumnya.

## Halaman web

Judul halaman menyebut hasil, bukan suasana. "Kompilasi program besar dalam 263 ms" mengalahkan "Rasakan masa depan pemrograman".

Satu halaman satu tugas utama. Tombol menyebut hasil tindakannya: "Unduh versi 1.3.1", bukan "Mulai perjalanan Anda".

Desain juga bisa slop. Gradasi ungu, kartu kaca, dan ikon emoji di semua judul adalah bawaan yang dipilih tanpa alasan. Pilih satu aksen, satu keluarga huruf, dan biarkan isi yang menonjol.

## Deskripsi dan rilis

Deskripsi repo cukup satu kalimat yang bisa dibedakan dari proyek tetangga. Catatan rilis menyebut perubahan yang dirasakan pengguna, bukan daftar commit.

## Komentar kode

Komentar menjelaskan alasan, bukan mengulang baris berikutnya. `// naikkan penghitung` tidak perlu. `// penghitung harus naik sebelum callback, callback membaca nilai baru` berguna.

## Prompt untuk AI

Minta AI menyebut fakta yang dipakai dan menandai yang belum terverifikasi.
Beri contoh gaya dari tulisan proyek sendiri.
Sesudah draf jadi, jalankan pemeriksa, lalu baca keras-keras.
Kalimat yang sulit diucapkan biasanya sulit dipahami.

## Evaluasi

Ukur tiga hal: berapa klaim yang punya bukti, berapa istilah yang konsisten, dan berapa contoh yang benar-benar jalan. Skor gaya tanpa tiga hal itu hanya hiasan.
