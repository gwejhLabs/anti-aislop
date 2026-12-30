---
name: interface-cleanup
description: Interface cleanup: strip decorative tells that read as machine-made, keep what works, and report what was cut and what needs a decision.
---

# Interface Cleanup

Dipakai saat halaman atau aplikasi terasa generik: dekorasi di mana-mana,
tetapi tugas penggunanya tidak lebih jelas.

## Bahan
- Layar yang dibersihkan, atau seluruh proyek bila tidak disebut
- Batas dari pemilik: berkas tertentu, teks saja, atau rencana dulu
- Tugas utama pengguna di layar itu

## Langkah
1. Inventaris tanda generiknya. Label kecil huruf kapital di atas
   tiap judul, nomor urut dekoratif sebelum tiap fitur, subjudul
   yang mengulang judul, keterangan yang menjelaskan tombol yang
   sedang dilihat, titik status yang tidak terhubung ke apa pun.
2. Uji tiap elemen dengan satu pertanyaan: kalau ini dibuang, apa
   yang hilang? Kalau jawabannya tidak ada, elemen itu dekorasi.
   Kalau yang hilang adalah informasi, perbaiki informasinya,
   jangan buang.
3. Bersihkan empat lapis: teks, dekorasi, gaya visual, dan perilaku.
   Teks yang mengulang dibuang. Dekorasi tanpa fungsi dibuang.
   Gaya yang seragam tanpa alasan dibuat punya hierarki. Perilaku
   palsu, seperti tombol terima kasih tanpa kiriman, dibuat nyata
   atau dibuang.
4. Chart ikut dibersihkan. Sumbu, legenda, dan label yang tidak
   menambah bacaan dibuang; satuan dan sumber tetap tinggal.
5. Hormati batas pemilik. Batas yang disebut dalam bahasa apa pun
   berlaku: satu berkas, teks saja, atau tampilkan rencana dulu
   sebelum mengubah.
6. Laporkan hasil potongannya. Sebut apa yang dibuang, kenapa, dan
   apa yang ditinggalkan untuk diputuskan pemilik. Pembersihan
   tanpa laporan membuat pemilik menebak apa yang berubah.

## Contoh
> Sebelum: label "FITUR" di atas judul, tiga kartu bernomor 01 02 03,
> subjudul mengulang judul, tombol dengan keterangan di bawahnya.
>
> Sesudah: judul langsung menyatakan manfaat, kartu tanpa nomor,
> subjudul berisi bukti, tombol berdiri sendiri.

## Checklist
- Tiap elemen lolos uji buang: yang tinggal punya fungsi.
- Teks, dekorasi, gaya, perilaku, dan chart semuanya ditinjau.
- Batas pemilik dipatuhi persis.
- Laporan menyebut yang dibuang dan yang menunggu keputusan.
