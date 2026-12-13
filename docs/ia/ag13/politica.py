"""Política (guardrails) del agente de soporte de RutaColca. Decide antes de ejecutar."""
import json
from math import isfinite


def evaluar(decision, politica, historial):
    accion, args = decision["accion"], decision.get("args", {})
    firma = (accion, json.dumps(args, sort_keys=True))
    if len(historial) >= politica["max_pasos"]:
        return "DETENER", "presupuesto de pasos agotado"
    if historial.count(firma) >= politica["max_repeticiones"]:
        return "DETENER", "la misma llamada se repite: posible bucle"
    regla = politica["herramientas"].get(accion, politica["por_defecto"])
    if regla not in {"permitir", "aprobar"}:
        return "BLOQUEAR", f"{accion} no está permitida para este rol"
    for campo, lim in politica.get("limites", {}).get(accion, {}).items():
        valor = args.get(campo)
        if "max" in lim or "mayor_que" in lim:
            if type(valor) not in (int, float) or (isinstance(valor, float) and not isfinite(valor)):
                return "BLOQUEAR", f"{campo} debe ser un número finito"
        if "mayor_que" in lim and valor <= lim["mayor_que"]:
            return "BLOQUEAR", f"{campo} debe ser mayor que {lim['mayor_que']}"
        if "max" in lim and valor > lim["max"]:
            return "BLOQUEAR", f"{campo}={valor} supera el máximo {lim['max']}"
        if "valores" in lim and valor not in lim["valores"]:
            return "BLOQUEAR", f"{campo}={valor} no está entre {lim['valores']}"
    if regla == "aprobar":
        return "APROBAR", "requiere aprobación humana"
    return "PERMITIR", "permitida por la política"
