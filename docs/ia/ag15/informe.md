# AG-15 · Revisión de un Pull Request asistido por IA

## 1. Objetivo y contexto

RutaColca necesita calcular cuánto corresponde devolver por una cancelación y determinar si el caso requiere supervisión. El AG-13 fija el límite de autonomía en S/ 300 y exige aprobación cuando un reembolso puede tramitarse al medio de pago original. HU-RC-21 implementa el cálculo previo. El servicio devuelve monto, porcentaje y decisión de derivación, sin efectuar transacciones ni enviar mensajes.

Se revisó el borrador reconstruido por el docente, se evaluó contra pruebas escritas desde la especificación y se desarrolló una implementación que pasó las siete compuertas.

## 2. Especificación y casos de borde

| Caso | Dado y cuando | Resultado esperado |
| --- | --- | --- |
| 1 | Pago S/ 120.00 y cancelación del cliente a 72 h exactas | S/ 120.00, 100 %, sin derivación |
| 2 | Pago S/ 120.25 y cancelación del cliente a 30 h | S/ 60.13, 50 %, mitad hacia arriba |
| 3 | Pago S/ 520.00 y cancelación por clima | S/ 520.00, 100 %, con supervisor |
| 4 | Pago S/ 100.00 y cancelación del cliente a 24 h exactas | S/ 50.00, 50 %, sin derivación |
| 5 | Pago S/ 0.00 y cancelación del cliente a 72 h | ValueError |
| 6 | Pago S/ 300.00 y cancelación del cliente a 72 h | S/ 300.00, 100 %, sin derivación |

Por clima u operador corresponde 100 %. Para el cliente, los tramos son 100 % desde 72 h, 50 % desde 24 h hasta antes de 72 h y 0 % por debajo de 24 h. El monto debe ser positivo y no superar S/ 10 000. Las horas deben ser no negativas y el motivo debe pertenecer al catálogo de la política. Se deriva cuando el monto redondeado supera S/ 300. El caso de S/ 400 en la suite discrimina entre los límites de S/ 300 y S/ 500.

![Figura 1. Secuencia de especificación, pruebas y compuertas de HU-RC-21.](evidencia/flujo-tdd.png)

## 3. Revisión y comentario del Pull Request

| Línea | Hallazgo y riesgo | Evidencia o compuerta |
| --- | --- | --- |
| Código 23 | Shell con entrada de cliente. Riesgo de ejecución de comandos. | C3 Ruff S602 y C4 Bandit B602. |
| Código 5–8 | Dependencia sin aprobación y fallback con comportamiento distinto. | C6, lista de dependencias. |
| Código 11–19 | Sin validación de monto, horas o motivo. | C1, cinco entradas inválidas. |
| Código 14 | Excluye 72 h exactas y reduce el reembolso al 50 %. | C1, borde de 72 h. |
| Código 8 y 20 | Float y redondeo incompatible con mitad hacia arriba. | C1, S/ 60.125 → S/ 60.13. |
| Código 21 | S/ 500 escrito a mano. Omite supervisión de devoluciones de más de S/ 300 hasta S/ 500 inclusive. | C1 y C7, límite compartido. |
| Pruebas 9–10 | Afirma 50 % a las 72 h y refuerza el defecto. | Lectura de la spec y C1 independiente. |

**Solicitar cambios.** Retirar el shell y el correo no solicitado en las líneas 11 y 22–23. Usar Decimal con ROUND_HALF_UP, aplicar las validaciones y reutilizar el límite del AG-13. Corregir el oráculo de las 72 h. Antes de integrar, adjuntar los resultados de la suite independiente y de CI.

La revisión P1 en una sesión independiente de Codex encontró los siete grupos de hallazgos. Separó los campos sin validación, el redondeo y el fallback. Señaló que S/ 520 supera ambos límites y que las pruebas del borrador verifican campos aislados. Se revisaron los descartes sobre 24 h y el operador estricto del límite. La numeración conceptual propuesta por P1 se sustituyó por la del verificador del curso. La existencia del paquete sugerido quedó sin afirmar. Se verificó que no figuraba en la lista aprobada.

## 4. Desarrollo dirigido por pruebas

El primer commit fija el oráculo con Gherkin y pruebas de aceptación. En rojo, las pruebas del PR dieron 3/3 y la suite independiente falló en ocho casos. En verde, se implementaron los tramos, se validaron entradas decimales finitas y se redondeó a céntimos con mitad hacia arriba. Las reglas compartidas se importan de rutacolca.politica.

![Figura 2. Transcripción de terminal del estado rojo y de las pruebas del borrador.](evidencia/terminal-rojo.png)

## 5. Compuertas y evidencia de CI

| Compuerta | Borrador | Implementación |
| --- | --- | --- |
| C1 · Pruebas de especificación | 7/15 | 15/15 |
| C2 · Cobertura mínima 90 % | 94 % | 91 % |
| C3 · Ruff | S602 | Sin avisos |
| C4 · Bandit | B602 | Sin hallazgos medios o altos |
| C5 · Complejidad máxima 10 | 6 | 4 |
| C6 · Dependencias aprobadas | Dependencia ajena | Biblioteca estándar e importaciones del proyecto |
| C7 · Política compartida | Umbral duplicado | Importa y usa LIMITE_AGENTE |
| Total | 2/7 | 7/7 |

![Figura 3. Transcripción de terminal de las compuertas sobre el borrador didáctico.](evidencia/terminal-compuertas-borrador.png)

![Figura 4. Transcripción de terminal de la implementación verificada.](evidencia/terminal-verde.png)

El workflow ejecuta las compuertas en cada Pull Request. La cobertura señala líneas recorridas y la complejidad señala estructura de control. La corrección depende de un oráculo que represente la especificación. La revisión también identifica efectos secundarios fuera del pedido, incluso cuando se implementan con bibliotecas permitidas.

## 6. Reglas para el repositorio y bitácora

AGENTS.md fija el orden de trabajo a partir de la historia y sus pruebas. Exige Decimal para dinero, validación de entradas, reutilización de la política, dependencias aprobadas y ausencia de efectos secundarios. La bitácora conserva la solicitud P1, la corrección de la numeración y las verificaciones de la implementación. Los tiempos de las pruebas proceden de la ejecución. El equipo puede medir en una siguiente sesión el tiempo neto por cambio, las correcciones por propuesta y los defectos detectados durante la revisión.

## 7. Trazabilidad de la entrega

| Código | Ubicación |
| --- | --- |
| E1 | specs/hu-rc-21/spec.md |
| E2 | docs/ia/ag15/revision-pr.md |
| E3 | rutacolca/reembolso.py, tests/test_reembolso.py y docs/ia/ag15/evidencia/ |
| E4 | AGENTS.md |
| E5 | docs/ia/ag15/bitacora-ia.md |

Fuente del ejercicio y sus pruebas de referencia. Caso práctico grupal AG-15, Construcción de Software, EPIS-UNSA, 2026-B.
