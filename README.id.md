# Indonesian Humanizer
Penyunting frasa Bahasa Indonesia secara lokal, dengan delapan aturan konservatif dan panduan terpisah untuk penulisan berbantuan AI.

## Mulai
Persyaratan: Python 3.10 atau lebih baru.

```sh
python -m pip install .
python -m indonesian_humanizer examples/input.txt --report
python -m unittest discover -s tests -v
```

Panduan penulisan bagi asisten AI ada di `skill/SKILL.md`. CLI ini bukan model AI: kemampuan menyusun ulang paragraf dan memahami konteks hukum/audit perlu asisten AI terpisah. Periksa hasil sebelum dipakai dalam laporan resmi. Data input tidak dikirim ke layanan eksternal oleh CLI.
