"""Mencetak materi/*.html ke PDF dengan Chrome dan memeriksa halaman yang meluap."""
import subprocess, sys, tempfile
from pathlib import Path
import pymupdf
R = Path(__file__).resolve().parent.parent
for h, f in (("panduan", "panduan-fasilitator"), ("lembar", "lembar-peserta")):
    o = R / "files" / f"{f}.pdf"; subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe", "--headless=new", "--no-pdf-header-footer", "--virtual-time-budget=6000", f"--user-data-dir={tempfile.mkdtemp()}", f"--print-to-pdf={o}", (R / "materi" / f"{h}.html").as_uri()], capture_output=True)
    d = pymupdf.open(o); print(f, len(d), "halaman")
    if len(sys.argv) > 1: [p.get_pixmap(dpi=62).save(f"{sys.argv[1]}/{f}-{i+1}.png") for i, p in enumerate(d)]
