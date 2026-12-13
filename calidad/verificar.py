"""Compuertas de calidad de HU-RC-21. Uso: python calidad/verificar.py rutacolca.reembolso."""

import ast
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

RAIZ = pathlib.Path(__file__).resolve().parents[1]
APROBADAS = {
    linea for linea in (RAIZ / "calidad" / "dependencias_aprobadas.txt").read_text().splitlines()
    if linea and not linea.startswith("#")
}


def correr(*args, env=None):
    return subprocess.run([sys.executable, "-m", *args], cwd=RAIZ, env=env, capture_output=True, text=True)


def main(modulo):
    archivo = RAIZ / (modulo.replace(".", "/") + ".py")
    entorno = {**os.environ, "MODULO": modulo}
    resultados = []

    def compuerta(nombre, ok, detalle):
        resultados.append(ok)
        print(f"{'PASA ' if ok else 'FALLA'} {nombre:<25} {detalle}")

    with tempfile.TemporaryDirectory(prefix="rutacolca-cobertura-") as temporal:
        cobertura = pathlib.Path(temporal) / "cobertura.json"
        entorno["COVERAGE_FILE"] = str(pathlib.Path(temporal) / ".coverage")
        r = correr("pytest", "-q", "-p", "no:cacheprovider", "tests", f"--cov={modulo}",
                   f"--cov-report=json:{cobertura}", env=entorno)
        salida = (r.stdout.strip() or r.stderr.strip()).splitlines()
        compuerta("1. Pruebas de la spec", r.returncode == 0, salida[-1] if salida else "sin salida")
        cov = json.loads(cobertura.read_text())["totals"]["percent_covered"] if cobertura.exists() else 0
        compuerta("2. Cobertura >= 90 %", cov >= 90, f"{cov:.0f} %")

    r = correr("ruff", "check", "--select", "E,F,B,S", "--output-format", "concise", str(archivo))
    avisos = re.findall(r"\.py:\d+:\d+: (\w+)", r.stdout)
    detalle = ", ".join(avisos) or (r.stderr.strip() if r.returncode else "sin avisos")
    compuerta("3. Estilo y errores", r.returncode == 0, detalle)

    r = correr("bandit", "-q", "-f", "json", str(archivo))
    informe = json.loads(r.stdout) if r.stdout and r.returncode in (0, 1) else {}
    ids = sorted({i["test_id"] for i in informe.get("results", []) if i["issue_severity"] in ("MEDIUM", "HIGH")})
    bandit_ok = bool(informe) and not informe.get("errors") and not ids
    compuerta("4. Seguridad (bandit)", bandit_ok,
              ", ".join(ids) or ("sin hallazgos medios o altos" if bandit_ok else "análisis incompleto"))

    r = correr("radon", "cc", "-j", str(archivo))
    bloques = json.loads(r.stdout) if r.returncode == 0 and r.stdout else {}
    cc = max((b["complexity"] for lista in bloques.values() if isinstance(lista, list) for b in lista), default=0)
    radon_ok = r.returncode == 0 and bool(bloques) and all(isinstance(b, list) for b in bloques.values())
    compuerta("5. Complejidad <= 10", radon_ok and cc <= 10, f"máxima {cc}" if radon_ok else "análisis incompleto")

    codigo = archivo.read_text(encoding="utf-8")
    nodos = list(ast.walk(ast.parse(codigo)))
    imports = {a.name.split(".")[0] for n in nodos if isinstance(n, ast.Import) for a in n.names}
    imports.update(n.module.split(".")[0] for n in nodos if isinstance(n, ast.ImportFrom) and n.module and not n.level)
    ajenas = sorted(imports - sys.stdlib_module_names - APROBADAS - {"rutacolca"})
    compuerta("6. Dependencias aprobadas", not ajenas, ", ".join(ajenas) or "solo stdlib, aprobadas o internas")

    importa_limite = any(
        isinstance(n, ast.ImportFrom) and n.module == "rutacolca.politica"
        and any(a.name == "LIMITE_AGENTE" for a in n.names)
        for n in nodos
    )
    usa_limite = any(isinstance(n, ast.Name) and n.id == "LIMITE_AGENTE" and isinstance(n.ctx, ast.Load) for n in nodos)
    umbral_duplicado = any(
        isinstance(n, ast.Constant) and str(n.value) in {"300", "300.0", "300.00", "500", "500.0", "500.00"}
        for n in nodos
    )
    politica_ok = importa_limite and usa_limite and not umbral_duplicado
    compuerta("7. Regla de la política", politica_ok,
              "usa politica.LIMITE_AGENTE" if politica_ok else "límite compartido ausente o duplicado")

    print(f"\nResultado: {sum(resultados)}/{len(resultados)} compuertas")
    return 0 if all(resultados) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "rutacolca.reembolso"))
