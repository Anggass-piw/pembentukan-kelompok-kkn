"""Ekspor kelompok KKN ke CSV beserta ringkasan keseimbangan."""
from pathlib import Path
import pandas as pd
from simulated_annealing import optimize
from balance_constraints import load_students

ROOT = Path(__file__).resolve().parents[1]


def export_groups(out=ROOT / "kelompok_kkn.csv"):
    df = load_students()
    n_groups = int(df.attrs.get("n_groups", 8)) if "n_groups" in df.attrs else 8
    res = optimize(df, n_groups=n_groups)
    rows = []
    for k, g in enumerate(res["groups"], start=1):
        g = g.copy(); g.insert(0, "kelompok", f"KKN-{k:02d}")
        g.insert(1, "peran", ["Ketua"] + ["Anggota"] * (len(g) - 1))
        rows.append(g)
    all_groups = pd.concat(rows, ignore_index=True)
    all_groups.to_csv(out, index=False)
    summary = []
    for k, g in enumerate(res["groups"], start=1):
        gender = g["gender"].value_counts()
        summary.append({"kelompok": f"KKN-{k:02d}", "jumlah": len(g), "L": int(gender.get("L", 0)), "P": int(gender.get("P", 0)),
                        "rata_ipk": round(g["gpa"].mean(), 2), "jumlah_jurusan": g["major"].nunique(),
                        "ketua": g["nama"].iloc[0]})
    summary_df = pd.DataFrame(summary)
    summary_df.to_csv(ROOT / "ringkasan_kelompok.csv", index=False)
    return all_groups, summary_df, res


if __name__ == "__main__":
    grp, summ, res = export_groups()
    print("biaya awal:", round(res["initial_cost"], 3), "-> akhir:", round(res["best_cost"], 3))
    print(summ.to_string(index=False))
    print("file:", ROOT / "kelompok_kkn.csv")
