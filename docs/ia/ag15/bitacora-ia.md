# AG-15 · Bitácora de IA

| Paso | Solicitud | Resultado y verificación |
| --- | --- | --- |
| P1 · Segunda revisión | «Revisa estáticamente el borrador didáctico según HU-RC-21. Enumera defectos con línea, severidad, riesgo y compuerta». | Codex gpt-6.3-astra emitió una revisión independiente en modo de solo lectura. La revisión principal cotejó código, líneas, escenarios y resultados reales. |
| Diseño | Completar 24 h exactas, monto cero y límite del agente en Gherkin, preservando los criterios del enunciado. | Se comprobó cada criterio contra la suite del curso. El primer commit contiene la especificación y las pruebas. |
| Implementación | Calcular con Decimal y ROUND_HALF_UP, validar el dominio y usar LIMITE_AGENTE y MOTIVOS. Mantener una función pura. | Se corrigió la asignación de las compuertas que P1 hizo con etiquetas conceptuales. La primera implementación ejecutada pasó 15/15 y 7/7. |
| Verificación | Comparar el borrador y la implementación contra las mismas pruebas independientes. | Se guardaron transcripciones reales de las ejecuciones. Se dejó el borrador didáctico fuera del paquete productivo. |

El registro identifica una corrección al análisis de P1 y cero iteraciones por fallos de la implementación final en la suite oficial. Los tiempos registrados por pytest se muestran en las capturas. El tiempo humano total y la revisión individual de los integrantes no se midieron durante esta sesión.
