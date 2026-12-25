# pembentukan-kelompok-kkn

Pembentukan kelompok KKN yang seimbang (gender, jurusan, IPK, kepemimpinan, keterampilan) dengan simulated annealing dan ekspor kelompok.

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
