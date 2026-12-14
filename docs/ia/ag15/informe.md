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
| 6a | Pago S/ 300.00 y cancelación por clima 5 h antes | S/ 300.00, 100 %, sin derivación |
| 6b | Pago S/ 300.01 y cancelación por clima 5 h antes | S/ 300.01, 100 %, con supervisor |

Por clima u operador corresponde 100 %. Para el cliente, los tramos son 100 % desde 72 h, 50 % desde 24 h hasta antes de 72 h y 0 % por debajo de 24 h. El monto debe ser positivo y no superar S/ 10 000. Las horas deben ser no negativas y el motivo debe pertenecer al catálogo de la política. Se deriva cuando el monto redondeado supera S/ 300. El escenario 6 tiene dos ejemplos que aíslan la regla de supervisión. Con S/ 300.00 ambos umbrales coinciden. Con S/ 520.00 ambos derivan. Con S/ 300.01 el borde queda probado: la versión correcta deriva y el borrador devuelve false. Cancelar por clima fija el reembolso en 100 % y evita que el defecto de las 72 h interfiera. La suite conserva la comprobación adicional de S/ 400.

![Figura 1. Secuencia de especificación, pruebas y compuertas de HU-RC-21.](evidencia/flujo-tdd.png)

## 3. Revisión y comentario del Pull Request

| Línea | Hallazgo y riesgo | Evidencia o compuerta |
| --- | --- | --- |
| Código 23 | Shell con entrada de cliente. Riesgo de ejecución de comandos. | C3 Ruff S602 y C4 Bandit B602. |
| Código 5–8 | Dependencia sin aprobación y fallback con comportamiento distinto. | C6, lista de dependencias. |
| Código 11–19 | Sin validación de monto, horas o motivo. | C1, cinco entradas inválidas. |
| Código 14 | Excluye 72 h exactas y reduce el reembolso al 50 %. | C1, borde de 72 h. |
| Código 8 y 20 | Float y redondeo incompatible con mitad hacia arriba. | C1, S/ 60.125 → S/ 60.13. |
| Código 21 | S/ 500 escrito a mano. Omite supervisión de devoluciones de más de S/ 300 hasta S/ 500 inclusive. | C1, borde de S/ 300.01, y C7, límite compartido. |
| Pruebas 9–10 | Afirma 50 % a las 72 h y refuerza el defecto. | Lectura de la spec y C1 independiente. |

**Solicitar cambios.** Retirar el shell y el correo no solicitado en las líneas 11 y 22–23. Usar Decimal con ROUND_HALF_UP, aplicar las validaciones y reutilizar el límite del AG-13. Corregir el oráculo de las 72 h. Antes de integrar, adjuntar los resultados de la suite independiente y de CI.

| Comparación | Hallazgo verificado |
| --- | --- |
| Encontrado por ambos | Siete grupos de hallazgos: uso de shell con entrada del cliente, dependencia sin aprobación, validaciones ausentes, borde de 72 h, redondeo, umbral de supervisión y oráculo incorrecto de las pruebas. |
| Solo la IA en la primera lectura | Destacó que S/ 520 supera ambos umbrales y que las pruebas del borrador verifican un solo campo por caso. Separó el uso de float del fallback con round. |
| Solo la revisión principal | Ejecutó las pruebas y vinculó los hallazgos a Ruff S602, Bandit B602 y las compuertas reales de la especificación, dependencias y política compartida. |
| Falsos positivos | Ningún defecto de código confirmado como falso positivo. El borde de 24 h y la comparación estricta para derivar son correctos. La dependencia se marcó como no aprobada tras contrastar la lista. |
| Omisiones de la IA | P1 identificó el umbral de S/ 500 y el límite del ejemplo de S/ 520, pero no propuso una prueba a S/ 300.01. También usó una numeración propia de compuertas, que se sustituyó por la del verificador del curso. |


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

La prueba dirigida del escenario 6 se volvió a ejecutar contra ambas versiones. El borrador falla en la aserción de derivación de S/ 300.01. La implementación supera el caso dirigido y mantiene 15/15 en la suite y 7/7 en las compuertas.

![Figura 5. Reejecución del borde de supervisión. El borrador falla y la implementación pasa.](evidencia/terminal-limite.png)

El workflow ejecuta las compuertas en cada Pull Request. La cobertura señala líneas recorridas y la complejidad señala estructura de control. La corrección depende de un oráculo que represente la especificación. La revisión también identifica efectos secundarios fuera del pedido, incluso cuando se implementan con bibliotecas permitidas.

## 6. Reglas para el repositorio y bitácora

AGENTS.md fija el orden de trabajo a partir de la historia y sus pruebas. Exige Decimal para dinero, validación de entradas, reutilización de la política, dependencias aprobadas y ausencia de efectos secundarios. Codex implementó HU-RC-21 dentro de la sesión de trabajo. P1 se hizo por separado con Codex gpt-6.3-astra en modo de solo lectura.

| Registro | Dato verificable |
| --- | --- |
| Correcciones durante el desarrollo inicial | 1 ajuste documentado a la revisión de P1: asociar hallazgos con las compuertas reales. 0 ciclos de corrección provocados por fallos de la implementación en la suite oficial. |
| Tiempo inicial del tramo de implementación | 9 min 55 s entre el commit de la especificación y las pruebas y el commit de la implementación. Es tiempo transcurrido e incluye verificaciones. |
| Tiempo de la segunda revisión P1 | Aproximadamente 45 s entre el inicio de la sesión y el guardado de la respuesta. |
| Revisión posterior del informe | Cuatro observaciones recibidas del usuario a partir del análisis de Claude. Una cambió el escenario y su prueba. Tres mejoraron comparación, bitácora y trazabilidad. |

La bitácora del E5 registra las solicitudes, el asistente utilizado y las fuentes de tiempo. El tiempo activo de cada integrante del grupo no se midió.

## 7. Trazabilidad de la entrega

[Repositorio de RutaColca](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5) · [PR #1 de implementación y revisión](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/pull/1) · [PR #3 de corrección del AG-15](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/pull/3).

El comentario de revisión del equipo está en la descripción del PR #1, sección «Revisión del borrador didáctico». El borrador lo distribuyó el curso como material de trabajo. Su PR de IA forma parte de la simulación y carece de un enlace independiente. [Abrir el comentario en el PR #1](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/pull/1).

| Código | Entregable y evidencia |
| --- | --- |
| E1 | [Especificación HU-RC-21 y escenario 6](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/261eefb/specs/hu-rc-21/spec.md) |
| E2 | [Hoja de revisión y comparación con P1](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/fix/ag15-criterio-y-evidencias/docs/ia/ag15/revision-pr.md) |
| E3 | [Implementación de reembolsos](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/main/rutacolca/reembolso.py), [pruebas corregidas](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/261eefb/tests/test_reembolso.py) y [salida del caso dirigido](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/261eefb/docs/ia/ag15/evidencia/limite-supervision.txt) |
| E4 | [Reglas de trabajo para el asistente](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/main/AGENTS.md) |
| E5 | [Bitácora de IA, correcciones y tiempos](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/fix/ag15-criterio-y-evidencias/docs/ia/ag15/bitacora-ia.md) |

[Compuertas ejecutadas para el PR #1](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/actions/runs/49173029257/job/151268019019) · [Ejecución de CI del nuevo caso de borde](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/actions/runs/49182226377/job/151297582492).

Fuente del ejercicio y sus pruebas de referencia. Caso práctico grupal AG-15, Construcción de Software, EPIS-UNSA, 2026-B.
