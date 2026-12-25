"""Fungsi biaya ketidakseimbangan kelompok KKN: gender, jurusan, IPK, dan keterampilan."""
import numpy as np
import pandas as pd

MAJORS = ["Teknik", "Ekonomi", "FISIP", "Hukum", "Pertanian", "Kedokteran"]
SKILLS = ["media", "bahasa", "data", "desain", "organisasi"]


def load_students(path=None):
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    return pd.read_csv(path or root / "data/mahasiswa.csv")


def group_cost(group, target_size=5):
    """Biaya makin kecil makin seimbang: gender, jurusan, IPK, kepemimpinan, keterampilan."""
    n = len(group)
    if n == 0:
        return 1e6
    gender = group["gender"].value_counts()
    gender_pen = abs(gender.get("L", 0) - n / 2) / n
    major_counts = group["major"].value_counts()
    major_pen = 1 - (len(major_counts) / min(n, len(MAJORS)))
    gpa_pen = group["gpa"].std(ddof=0) if n > 1 else 0.0
    lead_pen = abs(group["leadership"].mean() - 0.5)
    skill_pen = np.mean([abs(group[s].mean() - 0.5) for s in SKILLS])
    size_pen = ((n - target_size) ** 2) / (target_size ** 2)
    return float(gender_pen * 1.0 + major_pen * 1.2 + gpa_pen * 0.8 + lead_pen * 1.0 + skill_pen * 0.6 + size_pen * 2.0)


def total_cost(groups):
    return float(sum(group_cost(g) for g in groups))


if __name__ == "__main__":
    df = load_students()
    print("mahasiswa:", len(df), "| jurusan:", df["major"].nunique(), "| biaya 1 kelompok contoh:", round(group_cost(df.head(5)), 3))
