---
name: fact-guard
description: Fact guard and slop score: keep every number, qualifier, and duty through an edit, leave a visible gap instead of inventing, and score each finding by rule.
---

# Fact Guard and Slop Score

Dipakai saat mengedit tulisan orang atau draf AI: hasil harus lebih
natural tanpa mengubah isi. Skor slop 0 sampai 100, tiap poin
tertelusur ke satu aturan pemeriksa, bukan kesan umum.

## Bahan
- Draf asli, disimpan apa adanya sebelum diedit
- Catatan fakta dari penulis, bila ada
- Medium dan pembaca: caption, README, surat, halaman produk

## Langkah
1. Tentukan tugasnya: periksa saja, perbaiki titik lemah, atau
   ceritakan ulang. Draf buatan model yang cuma dipoles per baris
   tetap menyimpan kerangka mesinnya; ceritakan ulang dari catatan
   fakta, simpan baris yang memang suara penulis: lelucon, pengakuan,
   pilihan, sapaan langsung.
2. Lindungi fakta sebelum memoles. Angka, satuan, tanggal, nama,
   harga, kutipan, tautan, dan sitasi tidak berubah. Kata yang
   mempersempit fakta ikut tinggal: hingga, minimal, maksimal,
   sekitar, hanya, rata-rata, up to, at least, only.
3. Kepastian dan kewajiban tidak bergeser. Mungkin tidak jadi pasti,
   rencana tidak jadi hasil, wajib tidak melunak jadi disarankan,
   saran tidak naik jadi kewajiban. Peran juga tinggal: membantu
   menjawab bukan menjawab.
4. Jangan mengarang. Pengalaman, perasaan, pelanggan, angka, atau
   sumber yang tidak diberikan penulis tidak ditambah. Fakta yang
   hilang ditinggalkan sebagai celah yang terlihat, misalnya
   [fill in: berapa pesanan?] atau [isi: kata pembeli sesudahnya],
   atau kalimatnya dipotong. Catatan tipis menghasilkan teks pendek.
5. Kerangka mesin dibuang, penulisnya jangan. Rangka kontras panggung
   (bukan-cuma-X-tapi-Y) dipotong kecuali ada pihak yang
   sungguh memegang pandangan sebaliknya. Kehangatan, salam penutup
   yang spesifik, dan janji penjual adalah isi, bukan hiasan.
6. Dua putaran. Putaran satu tulis versi pertama. Putaran dua kutip
   tiga kalimat terkaku, lalu cek yang rusak saat mengedit:
   fakta kecil hilang, kalimat penulis hilang, nada bergeser,
   register berubah, tiga kalimat pendek beruntun yang harusnya
   menyambung.
7. Jalankan pemeriksa sebelum dan sesudah:
   `python3 tools/check.py draf.md --score` untuk skor dan temuan
   per aturan, lalu
   `python3 tools/check.py --compare asli.md hasil.md` untuk
   memastikan tidak ada angka, tanggal, kutipan, tautan, atau kata
   pembatas yang hilang. Skor 0 bukan tujuan; temuan yang tinggal
   adalah pertanyaan, bukan vonis.

## Contoh
> Sebelum: refund kami mengalami transformasi menyeluruh dan kini
> jauh lebih cepat dari sebelumnya.
>
> Sesudah: refund sekarang 4 hari, sebelumnya 9 hari.
> [isi: tanggal portal baru dibuka]
Angka tinggal, klaim kosong pergi, fakta yang belum ada jadi celah,
bukan karangan.

## Checklist
- Setiap poin skor bisa ditunjuk aturannya di keluaran pemeriksa.
- Perbandingan asli lawan hasil: nol fakta hilang tanpa alasan.
- Celah [fill in] hanya untuk fakta yang memang tidak diberikan.
- Register dan kehangatan penulis sama seperti draf.
- Tidak menjanjikan lolos detektor AI; temuan berarti terbaca
  generik, bukan bukti siapa penulisnya.
