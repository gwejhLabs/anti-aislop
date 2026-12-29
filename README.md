# anti-aislop

Tulisan yang bagus menyebut benda, angka, dan akibatnya. anti-aislop membantu memeriksa draf sebelum diterbitkan: frasa generik ditandai, klaim tanpa bukti ditanya, dan kalimat yang berputar-putar dipangkas.

Toolkit ini lahir dari kebutuhan nyata di proyek gwejhLabs.
Dokumentasi, halaman web, dan deskripsi rilis sering terdengar rapi tetapi kosong.
Masalahnya bukan tata bahasa, melainkan tidak ada fakta yang bisa dipegang pembaca.

## Pakai

```sh
python3 tools/check.py README.md
python3 tools/check.py docs/ --json
```

Pemeriksa hanya menandai. Ia tidak menulis ulang teks dan tidak memberi skor "persentase AI". Keputusan akhir tetap di penulis, karena konteks menentukan apakah sebuah frasa memang tepat.

## Isi

- [Panduan](docs/guide.md) untuk Markdown, web, deskripsi, dan komentar kode.
- [Checklist](docs/checklist.md) sebelum menerbitkan.
- [Contoh sebelum dan sesudah](examples/before-after.md).
- [Template README](templates/README.md) dan [template halaman web](templates/website.html).
- [Menulis halaman web](docs/web.md), [deskripsi](docs/description.md), [gaya kata](docs/voice.md), dan [evaluasi](docs/evaluation.md).
- Profil suara di `styles/`: teknis, santai, rilis, web.
- Prompt siap pakai di `prompts/` untuk menulis dan merevisi.
- Korpus evaluasi di `eval/`, jalankan `python3 eval/run.py`.
- [Perpustakaan skill AI](skills/README.md): logo, gambar, video, suara, musik, web, UI, kode, dokumentasi, prompt, evaluasi, agen, RAG, data, keamanan.
- [Skill logo](docs/logo.md) dan [contoh R simple](examples/logo-r.svg).
- [Sumber yang dipelajari](docs/sources.md) dan [pemberitahuan pihak ketiga](THIRD_PARTY_NOTICES.md).

## Aturan ringkas

1. Sebut siapa melakukan apa.
2. Angka tanpa konteks belum jadi bukti. Tulis pembanding dan cara mengukurnya.
3. Satu istilah untuk satu konsep. Jangan berganti nama di tengah dokumen.
4. Contoh harus bisa dijalankan, atau diberi label contoh ilustrasi.
5. Batasan ditulis apa adanya. "Belum diuji di Windows" lebih berguna daripada "mendukung berbagai platform".
6. Hapus kalimat yang tetap benar untuk proyek apa pun. Kalimat seperti itu tidak memberi informasi.

## English

Good writing names things, numbers, and consequences. anti-aislop checks a draft before publication: stock phrases get flagged, unsupported claims get questioned, and circular sentences get cut.

```sh
python3 tools/check.py README.md
```

The checker only flags. It does not rewrite text and it does not score how "AI-like" a draft is. Context decides whether a phrase fits, and that call stays with the writer.

## Lisensi

Apache-2.0. Lihat [LICENSE](LICENSE). Gagasan dari proyek lain dicatat di [docs/sources.md](docs/sources.md); kode dan teks di repo ini ditulis untuk anti-aislop.
