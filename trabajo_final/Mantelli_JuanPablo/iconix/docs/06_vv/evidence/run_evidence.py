#!/usr/bin/env python3
"""Regenera la evidencia V&V: pytest + cobertura de ramas (pytest-cov) -> pytest_last_run.txt.

Uso (desde cualquier directorio):  python3 deploy/iconix/docs/06_vv/evidence/run_evidence.py

Alcance de la cobertura (se declara en el propio archivo de salida):
  - Total: los 7 módulos de control (punch_rules, geolocation, attendance_status,
    overtime_rules, punch_validation_chain, punch_inconsistencies, payroll_export).
  - Informativo: routers/pre_liquidations.py (se prueban review y export).
Las ramas son las que mide coverage.py con --cov-branch (saltos entre líneas).
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
BACKEND = REPO / "backend"
OUT = HERE / "pytest_last_run.txt"
HTML = HERE / "htmlcov"

MODULES = [
    "punch_rules",
    "geolocation",
    "attendance_status",
    "overtime_rules",
    "punch_validation_chain",
    "punch_inconsistencies",
    "payroll_export",
]
ORDER = sorted(MODULES)

NA = "No alcanzable (codigo defensivo)"
ART = "Alcanzada por un test, pero coverage.py no la registra en Python 3.9 (la sentencia continue se optimiza)"
JUSTIFICACION = {
    ("overtime_rules", 254, 255): NA + ": 'posteriores' nunca es negativo",
    ("overtime_rules", 256, 257): NA + ": 'posteriores' nunca supera los minutos trabajados",
    ("punch_inconsistencies", 145, 121): NA + ": una fichada solo puede ser check_in o check_out",
    ("punch_inconsistencies", 169, 170): NA + ": build_sessions_from_punches siempre asigna una entrada a cada sesion",
    ("punch_inconsistencies", 172, 173): ART + " (test_session_entry_outside_period_is_ignored)",
    ("punch_inconsistencies", 220, 221): ART + " (test_closed_session_without_shifts_is_not_evaluated)",
}


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=BACKEND, text=True, capture_output=True)


def pct(a: int, b: int) -> str:
    return f"{round(100 * a / b)}%" if b else "—"


def main() -> int:
    tmp = Path(tempfile.mkdtemp())
    cov7, covr = tmp / "cov7.json", tmp / "covr.json"

    cmd = [sys.executable, "-m", "pytest", "tests/", "-v"]
    for m in MODULES:
        cmd.append(f"--cov=app.services.{m}")
    cmd += ["--cov-branch", "--cov-report=term-missing", f"--cov-report=html:{HTML}", f"--cov-report=json:{cov7}"]
    r1 = run(cmd)
    text = r1.stdout + r1.stderr

    r2 = run([sys.executable, "-m", "pytest", "tests/", "-q", "--cov=app.routers.pre_liquidations",
              "--cov-branch", f"--cov-report=json:{covr}"])

    data = json.loads(cov7.read_text())
    rows, tot = [], [0, 0, 0, 0]
    by_name = {Path(k).stem: v["summary"] for k, v in data["files"].items()}
    for name in ORDER:
        s = by_name[name]
        st, cv = s["num_statements"], s["covered_lines"]
        br, bc = s["num_branches"], s["covered_branches"]
        rows.append((name, st, cv, br, bc))
        tot = [tot[0] + st, tot[1] + cv, tot[2] + br, tot[3] + bc]

    L = ["", "", "================ RESUMEN LINEAS / RAMAS (7 modulos de control) ================",
         "modulo                         sent.  cub.  lineas  ramas  cub.  ramas%"]
    for name, st, cv, br, bc in rows:
        L.append(f"{name + '.py':<30} {st:>5} {cv:>5} {pct(cv, st):>7} {br:>6} {bc:>5} {pct(bc, br):>7}")
    L.append(f"{'TOTAL':<30} {tot[0]:>5} {tot[1]:>5} {pct(tot[1], tot[0]):>7} {tot[2]:>6} {tot[3]:>5} {pct(tot[3], tot[2]):>7}")
    L.append("Criterio declarado: RAMAS (coverage.py --cov-branch). Alcance: estos 7 modulos; ver evidence/README.md.")

    L += ["", "Ramas sin cubrir y su justificacion:"]
    for k, v in sorted(data["files"].items()):
        for a, b in v["missing_branches"]:
            why = JUSTIFICACION.get((Path(k).stem, a, b), "SIN JUSTIFICAR")
            L.append(f"  {Path(k).name}:{a}->{b}  {why}")
    L.append("(La columna Cover de pytest-cov arriba combina lineas y ramas.)")

    rr = json.loads(covr.read_text())
    rs = next(v["summary"] for k, v in rr["files"].items() if k.endswith("pre_liquidations.py"))
    L += ["", "====== INFORMATIVO: router pre_liquidations.py (fuera del total de arriba) ======",
          "Se prueban review y export (SUP-005). Crear, listar, refrescar y anular quedan fuera del alcance CORE.",
          f"Archivo completo: lineas {rs['covered_lines']}/{rs['num_statements']} = {pct(rs['covered_lines'], rs['num_statements'])}"
          f" | ramas {rs['covered_branches']}/{rs['num_branches']} = {pct(rs['covered_branches'], rs['num_branches'])}",
          "Comando: pytest tests/ --cov=app.routers.pre_liquidations --cov-branch --cov-report=term-missing",
          "", datetime.now(timezone.utc).strftime("UTC %Y-%m-%dT%H:%MZ"), f"Python {sys.version.split()[0]}"]
    OUT.write_text(text.rstrip("\n") + "\n" + "\n".join(L) + "\n", encoding="utf-8")

    print("\n".join(L[3:12]))
    return r1.returncode


if __name__ == "__main__":
    sys.exit(main())
