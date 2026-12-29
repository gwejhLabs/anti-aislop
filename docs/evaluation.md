# Evaluasi

Pemeriksa yang tidak pernah diuji akan menandai yang salah dan melewatkan yang penting. Folder `eval/` berisi korpus kecil untuk mengukur itu.

## Cara mengukur

- Korpus slop: paragraf yang sengaja ditulis generik. Pemeriksa harus menandai mayoritas barisnya.
- Korpus bersih: paragraf faktual dengan angka dan nama. Pemeriksa harus diam.
- Korpus revisi: versi slop yang sudah diperbaiki tetapi kehilangan satu fakta. Ini menguji manusia, bukan mesin: fakta yang hilang saat memangkas adalah kegagalan revisi yang paling sering terjadi.

Jalankan `python3 eval/run.py` untuk melihat hasil dua korpus pertama.

## Aturan menilai temuan

Temuan pemeriksa menyebut kebiasaan yang teramati, bukan menebak siapa penulisnya. "Frasa generik: inovatif" adalah temuan yang bisa ditindaklanjuti. "Terdeteksi AI 87%" bukan.

Penilaian akhir tetap manusia: baca drafnya keras-keras, tandai kalimat yang tidak akan diucapkan siapa pun, dan periksa apakah setiap klaim masih punya buktinya sesudah revisi.
