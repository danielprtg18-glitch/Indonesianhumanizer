# Indonesian Humanizer

Penyunting narasi Bahasa Indonesia yang mengurangi frasa mubazir secara lokal,
tanpa API, koneksi internet, atau dependensi saat dijalankan.

## Penggunaan
Gunakan Python 3.10 atau lebih baru. Jalankan dari direktori proyek:

```sh
python -m indonesian_humanizer examples/input.txt --report
python -m unittest discover -s tests -v
```

Untuk instalasi opsional: `python -m pip install .`.
Teks hasil ditampilkan melalui stdout; ringkasan perubahan melalui stderr.
File masukan tidak ditimpa.

Contoh: "Dalam rangka untuk meningkatkan kualitas layanan" menjadi
"Untuk meningkatkan kualitas layanan".

Untuk penyuntingan lebih mendalam (narasi audit, akademik, profesional,
percakapan), gunakan pedoman [skill/SKILL.md](skill/SKILL.md) pada asisten AI
yang kompatibel. CLI ini bukan model AI.

## Keterbatasan
Versi awal mempunyai delapan aturan frasa. Kutipan dan kode tertentu dilindungi,
tetapi tidak semua format dokumen dapat dikenali. Periksa konteks dan makna
hasil penyuntingan. Tidak ada jaminan lulus detektor AI. Jangan kirim data rahasia
ke layanan AI eksternal tanpa izin.

Lisensi MIT; usulan untuk publikasi atas persetujuan pemilik proyek.
