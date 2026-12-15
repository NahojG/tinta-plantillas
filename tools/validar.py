#!/usr/bin/env python3
"""Revisa las plantillas y el índice de esta fuente con las mismas reglas que aplica Tinta al instalar.

Uso: python3 tools/validar.py            (revisa todo)
     python3 tools/validar.py --indice   (además, reescribe tinta-plantillas.json)
"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MOTORES = {"tectonic", "pdflatex", "xelatex", "lualatex"}
PELIGROS = ["\\write18", "\\ShellEscape", "\\input{|", "\\input|", "\\directlua", "\\luaexec", "os.execute", "io.popen", "shellesc"]
TEXTO = {".tex", ".sty", ".cls", ".ltx", ".lua", ".def", ".cfg", ".bbx", ".cbx"}
ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,59}$")
LICENCIAS_LIBRES = {"CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "MIT", "LPPL-1.3c", "OFL-1.1"}


def codigo_activo(t: str) -> str:
    """Sin comentarios ni \\verb|…|: lo que solo se muestra no se ejecuta (igual que en Tinta)."""
    out = []
    for linea in t.splitlines():
        sal = []
        i = 0
        while i < len(linea):
            c = linea[i]
            if c == "\\":
                if linea.startswith("verb", i + 1) and not (i + 5 < len(linea) and linea[i + 5].isalpha()):
                    j = i + 5 + (1 if linea[i + 5:i + 6] == "*" else 0)
                    if j < len(linea):
                        k = linea.find(linea[j], j + 1)
                        i = len(linea) if k < 0 else k + 1
                        continue
                sal.append(linea[i:i + 2])
                i += 2
                continue
            if c == "%":
                break
            sal.append(c)
            i += 1
        out.append("".join(sal))
    return "\n".join(out)


def revisar(carpeta: Path) -> tuple[dict | None, list[str]]:
    mal = []
    ficha_p = carpeta / "plantilla.json"
    if not ficha_p.is_file():
        return None, ["falta plantilla.json"]
    try:
        f = json.loads(ficha_p.read_text(encoding="utf-8"))
    except Exception as e:
        return None, [f"plantilla.json no es JSON válido: {e}"]
    if f.get("formato") != 1:
        mal.append("formato debe ser 1")
    if not ID.match(str(f.get("id", ""))):
        mal.append("id: solo minúsculas, números y guiones (2 a 60)")
    if f.get("id") != carpeta.name:
        mal.append(f"el id ({f.get('id')}) debe ser igual al nombre de la carpeta ({carpeta.name})")
    for c in ("nombre", "tipo", "descripcion", "autor", "licencia", "version"):
        if not str(f.get(c, "")).strip():
            mal.append(f"falta «{c}» (en esta fuente es obligatorio)")
    if len(str(f.get("nombre", ""))) > 120:
        mal.append("nombre: máximo 120 caracteres")
    if f.get("licencia") and f["licencia"] not in LICENCIAS_LIBRES:
        mal.append(f"licencia «{f['licencia']}» no aceptada; usa una de: {', '.join(sorted(LICENCIAS_LIBRES))}")
    if f.get("motor") is not None and f.get("motor") not in MOTORES:
        mal.append(f"motor desconocido: {f.get('motor')}")
    if not re.match(r"^\d+\.\d+\.\d+$", str(f.get("version", ""))):
        mal.append("version: con el formato 1.0.0")
    archivos = [p for p in carpeta.rglob("*") if p.is_file() or p.is_symlink()]
    if len(archivos) > 300:
        mal.append("más de 300 archivos")
    if sum(p.stat().st_size for p in archivos if p.is_file()) > 20 * 1024 * 1024:
        mal.append("pesa más de 20 MB")
    for p in archivos:
        rel = p.relative_to(carpeta).as_posix()
        if p.is_symlink():
            mal.append(f"{rel}: no se aceptan enlaces simbólicos")
            continue
        if p.suffix.lower() in TEXTO:
            t = p.read_text(encoding="utf-8", errors="replace")
            if p.suffix.lower() != ".lua":
                t = codigo_activo(t)
            for x in PELIGROS:
                if x in t:
                    mal.append(f"{rel}: usa {x} (ejecutar programas no está permitido)")
    principal = carpeta / f.get("principal", "main.tex")
    if not principal.is_file():
        mal.append(f"falta el archivo principal {principal.name}")
    elif "\\documentclass" not in principal.read_text(encoding="utf-8", errors="replace"):
        mal.append(f"{principal.name} no tiene \\documentclass")
    return f, mal


def main() -> int:
    errores = 0
    entradas = []
    for carpeta in sorted((RAIZ / "plantillas").iterdir()):
        if not carpeta.is_dir():
            continue
        f, mal = revisar(carpeta)
        for m in mal:
            print(f"✗ {carpeta.name}: {m}")
        errores += len(mal)
        if f and not mal:
            print(f"✓ {carpeta.name}")
            entradas.append({
                "id": f["id"], "ruta": f"plantillas/{carpeta.name}", "version": f["version"],
                "nombre": f["nombre"], "tipo": f["tipo"], "descripcion": f["descripcion"],
                "archivos": sorted(p.relative_to(carpeta).as_posix() for p in carpeta.rglob("*") if p.is_file()),
            })
    indice_p = RAIZ / "tinta-plantillas.json"
    indice = json.loads(indice_p.read_text(encoding="utf-8"))
    nuevo = {**indice, "plantillas": entradas}
    if "--indice" in sys.argv:
        indice_p.write_text(json.dumps(nuevo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("tinta-plantillas.json actualizado")
    elif indice.get("plantillas") != entradas and not errores:
        print("✗ tinta-plantillas.json no está al día: corre «python3 tools/validar.py --indice» y súbelo")
        errores += 1
    print(f"\n{len(entradas)} plantilla(s) válida(s), {errores} problema(s)")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
