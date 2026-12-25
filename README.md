# pembentukan-kelompok-kkn

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pendidikan-3B82F6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Pembentukan kelompok KKN yang seimbang (gender, jurusan, IPK, kepemimpinan, keterampilan) dengan simulated annealing dan ekspor kelompok.

![Preview pembentukan-kelompok-kkn](assets/preview.png)

## Struktur Proyek

```
pembentukan-kelompok-kkn/
├── .gitignore
├── requirements.txt
├── data/
│   ├── mahasiswa.csv
├── src/
│   ├── balance_constraints.py
│   ├── group_exporter.py
│   ├── simulated_annealing.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/group_exporter.py
```

Hasil tersimpan di `kelompok_kkn.csv` dan `ringkasan_kelompok.csv`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
