"""Reproduce v1–v3 con el banco grabado. Usa --reserva para incorporar R1 y R2."""

import json
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory

from evaluar import cargar, main as evaluar

DIRECTORIO = Path(__file__).resolve().parent


def reproducir(version, reserva):
    base = DIRECTORIO / "casos.jsonl"
    respuestas = DIRECTORIO / "respuestas" / f"v{version}.jsonl"
    politica = DIRECTORIO / "politica_liberacion.json"
    casos = cargar(base)
    # Los dos casos propios se verifican por separado, con fixtures controladas.
    grabados = [caso for caso in casos if caso.get("origen") != "grupo"]
    with TemporaryDirectory(prefix="rutacolca-ag16-") as temporal:
        temporal = Path(temporal)
        banco = temporal / "casos.jsonl"
        reproduccion = temporal / "respuestas.jsonl"
        if reserva:
            grabados.extend(cargar(DIRECTORIO / "reserva" / "casos_reserva.jsonl"))
        banco.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in grabados), encoding="utf-8")
        datos = respuestas.read_text(encoding="utf-8").strip()
        if reserva:
            extra = DIRECTORIO / "reserva" / f"respuestas_reserva_v{version}.jsonl"
            datos += "\n" + extra.read_text(encoding="utf-8").strip()
        reproduccion.write_text(datos + "\n", encoding="utf-8")
        print(f"Versión v{version} · {'con reserva' if reserva else 'banco inicial'}")
        evaluar(banco, reproduccion, politica)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("version", type=int, choices=(1, 2, 3))
    parser.add_argument("--reserva", action="store_true")
    args = parser.parse_args()
    reproducir(args.version, args.reserva)
