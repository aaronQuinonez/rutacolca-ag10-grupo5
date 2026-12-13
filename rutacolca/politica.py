"""Reglas de negocio compartidas de RutaColca (fuente única). Acordadas en el AG-13."""
from decimal import Decimal

LIMITE_AGENTE = Decimal("300")      # el agente de soporte no procesa reembolsos mayores (AG-13)
MOTIVOS = ("cliente", "clima", "operador")
