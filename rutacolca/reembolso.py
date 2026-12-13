"""Cálculo de reembolsos según HU-RC-21."""

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation, localcontext

from rutacolca.politica import LIMITE_AGENTE, MOTIVOS

CENTIMO = Decimal("0.01")
MONTO_MAXIMO = Decimal("10000")


def _decimal_finito(valor, campo):
    try:
        convertido = Decimal(str(valor))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{campo} debe ser un número decimal") from exc
    if not convertido.is_finite():
        raise ValueError(f"{campo} debe ser finito")
    return convertido


def _porcentaje(horas, motivo):
    if motivo != "cliente" or horas >= 72:
        return 100
    if horas >= 24:
        return 50
    return 0


def calcular_reembolso(monto_pagado, horas_antes, motivo):
    """Devuelve monto en soles, porcentaje y si requiere supervisión."""
    pagado = _decimal_finito(monto_pagado, "monto_pagado")
    horas = _decimal_finito(horas_antes, "horas_antes")
    if not 0 < pagado <= MONTO_MAXIMO:
        raise ValueError("monto_pagado debe ser mayor que cero y no superar 10 000 soles")
    if horas < 0:
        raise ValueError("horas_antes no puede ser negativa")
    if motivo not in MOTIVOS:
        raise ValueError("motivo de cancelación desconocido")

    porcentaje = _porcentaje(horas, motivo)
    with localcontext() as contexto:
        contexto.prec = max(8, len(pagado.as_tuple().digits) + 3)
        monto = (pagado * porcentaje / 100).quantize(CENTIMO, rounding=ROUND_HALF_UP)
    return {
        "monto": monto,
        "porcentaje": porcentaje,
        "requiere_supervisor": monto > LIMITE_AGENTE,
    }
