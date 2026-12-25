"""Nilai 120 orang, uji coba kelas dengan pembanding, dan rentang ketidakpastiannya."""
import csv, json
from pathlib import Path
import numpy as np
from asumsi import *
R = Path(__file__).resolve().parent.parent / "data"; g = np.random.default_rng(BENIH)
def tulis(n, k, b):
    with open(R / n, "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(k); w.writerows(b)
orang, nilai, no = [], [], 0; ec = {c: g.normal(0, SIMPANG_CABANG) for c in CABANG}
for c in CABANG:
    for tim, n in (("Sales", SALES), ("Administrasi", ADMIN)):
        for _ in range(n):
            no += 1; i = f"K{no:03d}"; e = g.normal(0, 5); masa = round(float(g.gamma(1.6, 2.1)) + .3, 1); orang.append((i, c, tim, masa))
            for k, v in KETERAMPILAN.items():
                if v[0] == tim: nilai.append((i, c, tim, k, int(np.clip(round(v[1] + e * .6 + g.normal(0, SIMPANG_ORANG)), 15, 100)), int(np.clip(round(v[2] + e + ec[c] + (masa - 3.5) * .8 + g.normal(0, SIMPANG_ORANG)), 10, 100))))
tulis("karyawan.csv", "karyawan cabang tim masa_kerja_tahun".split(), orang); tulis("nilai.csv", "karyawan cabang tim keterampilan tes praktik".split(), nilai)
tulis("keterampilan.csv", "keterampilan tim standar data_cabang hasil sasaran satuan sebab_lain".split(), [(k, v[0], v[3], v[4], v[5], v[6], v[7], v[8]) for k, v in KETERAMPILAN.items()])
S = [o for o in orang if o[2] == "Sales"]; ikut_c, banding_c = ["Sidoarjo", "Malang", "Jember"], ["Gresik", "Kediri", "Probolinggo"]; U = []
for i, c, _, _ in S:
    kel = "Ikut kelas" if c in ikut_c else "Pembanding" if c in banding_c else None
    if not kel: continue
    z = g.normal(0, .18); s = 1 if kel == "Ikut kelas" else 2
    for masa, j in (("Sebelum", 0), ("8 minggu sesudah", s)): U.append((i, c, kel, masa, PERCAKAPAN, int(g.poisson(max(.2, UJI["tanya"][j] * np.exp(z)) * PERCAKAPAN)), int(g.binomial(PERCAKAPAN, np.clip(UJI["diskon"][j] * np.exp(-z), 0, 1))), int(g.binomial(PERCAKAPAN, np.clip(UJI["beli"][j] * np.exp(z * .6), 0, 1)))))
tulis("uji_coba.csv", "karyawan cabang kelompok masa percakapan pertanyaan_terbuka diskon_5_menit membeli".split(), U)
D = {}
for r in U: D.setdefault(r[2], {}).setdefault(r[0], {})[r[3]] = r[5:]
out = {}
for m, n in enumerate(("tanya", "diskon", "beli")):
    x = {k: np.array([(v["8 minggu sesudah"][m] - v["Sebelum"][m]) / PERCAKAPAN for v in D[k].values()]) for k in D}; a, b = x["Ikut kelas"], x["Pembanding"]; q = [g.choice(a, len(a)).mean() - g.choice(b, len(b)).mean() for _ in range(4000)]
    out[n] = dict(beda=round(float(a.mean() - b.mean()), 4), bawah=round(float(np.quantile(q, .025)), 4), atas=round(float(np.quantile(q, .975)), 4))
json.dump(out, open(R / "hasil_uji.json", "w", encoding="utf-8"), indent=1); print(out)
