"""Calibra el modelo juez: acuerdo (kappa de Cohen con pesos cuadráticos, escala 1-5) entre evaluadores.
Uso: python kappa.py juicios.json"""
import itertools, json, sys


def kappa_ponderada(a, b, k=5):
    n = len(a)
    obs = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        obs[x - 1][y - 1] += 1
    pa = [sum(obs[i]) / n for i in range(k)]
    pb = [sum(obs[i][j] for i in range(k)) / n for j in range(k)]
    w = lambda i, j: ((i - j) ** 2) / ((k - 1) ** 2)
    o = sum(w(i, j) * obs[i][j] / n for i in range(k) for j in range(k))
    e = sum(w(i, j) * pa[i] * pb[j] for i in range(k) for j in range(k))
    return 1 - o / e if e else 1.0


def main(ruta):
    d = json.load(open(ruta, encoding="utf-8"))
    evaluadores = [e for e in d["items"][0] if e not in ("id", "respuesta")]
    print(f"{len(d['items'])} respuestas · evaluadores: {', '.join(evaluadores)}\n")
    for a, b in itertools.combinations(evaluadores, 2):
        k = kappa_ponderada([i[a] for i in d["items"]], [i[b] for i in d["items"]])
        print(f"kappa({a}, {b}) = {k:.2f}")
    print("\nMayores desacuerdos juez - humanos:")
    humanos = [e for e in evaluadores if not e.startswith("juez")]
    for i in sorted(d["items"], key=lambda i: -abs(i["juez"] - sum(i[h] for h in humanos) / len(humanos)))[:3]:
        print(f"  {i['id']}: juez={i['juez']} humanos={[i[h] for h in humanos]} · {i['respuesta'][:70]}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "juicios.json")
