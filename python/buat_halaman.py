"""Menulis data.js untuk halaman."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent.parent; A = json.load(open(R / "data" / "angka.json", encoding="utf-8")); H = json.load(open(R / "data" / "hasil_uji.json"))
(R / "data.js").write_text("const D=" + json.dumps(dict(kt=A["keterampilan"], cabang=A["cabang"], uji=A["uji"], masa=A["masa"], hasil=H), ensure_ascii=False, separators=(",", ":")) + ";", encoding="utf-8"); print("data.js", (R / "data.js").stat().st_size)
