#!/usr/bin/env python3
"""Compila cada plantilla con su motor, sin shell-escape (lo usa la revisión automática)."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
fallas = 0
for carpeta in sorted((RAIZ / "plantillas").iterdir()):
    f = json.loads((carpeta / "plantilla.json").read_text(encoding="utf-8"))
    motor = f.get("motor") or "pdflatex"
    motor = "pdflatex" if motor == "tectonic" else motor
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "p"
        shutil.copytree(carpeta, dst, ignore=shutil.ignore_patterns("plantilla.json", "vistas"))
        for t in dst.rglob("*.tex"):
            t.write_text(t.read_text(encoding="utf-8").replace("{{TITULO}}", "Título de prueba"), encoding="utf-8")
        r = subprocess.run(["latexmk", f"-{ 'pdf' if motor == 'pdflatex' else motor }", "-interaction=nonstopmode", "-halt-on-error", "-no-shell-escape", f.get("principal", "main.tex")],
                           cwd=dst, capture_output=True, text=True, errors="replace", timeout=600)
        ok = r.returncode == 0
        print(("✓" if ok else "✗"), carpeta.name, f"({motor})")
        if not ok:
            fallas += 1
            print("\n".join(r.stdout.splitlines()[-25:]))
sys.exit(1 if fallas else 0)
