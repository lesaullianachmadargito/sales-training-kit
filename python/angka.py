"""Menjalankan sql/angka.sql di DuckDB, menulis data/angka.json."""
import duckdb, json
from pathlib import Path
R = Path(__file__).resolve().parent.parent; c = duckdb.connect()
for t, n in dict(nilai="nilai", karyawan="karyawan", keterampilan="keterampilan", uji="uji_coba").items(): c.execute(f"CREATE TABLE {t} AS SELECT * FROM read_csv_auto('{(R/'data'/(n+'.csv')).as_posix()}')")
o = {}
for b in (R / "sql" / "angka.sql").read_text(encoding="utf-8").split("-- ")[1:]:
    n, q = b.split("\n", 1); r = c.execute(q); k = [d[0] for d in r.description]; o[n.strip()] = [dict(zip(k, x)) for x in r.fetchall()]
json.dump(o, open(R / "data" / "angka.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=lambda x: float(x) if hasattr(x, "as_tuple") else str(x))
if __name__ == "__main__":
    for n, b in o.items():
        print("##", n, len(b))
        for x in b[:8]: print("  ", {k: (round(v, 3) if isinstance(v, float) else str(v)) for k, v in x.items()})
