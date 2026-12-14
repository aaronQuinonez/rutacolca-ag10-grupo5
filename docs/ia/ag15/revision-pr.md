# AG-15 · Revisión del Pull Request de HU-RC-21

## Decisión

**Solicitar cambios.** La línea 23 ejecuta una orden de shell con una entrada del cliente. Retirar el envío de correo y mantener el cálculo sin efectos secundarios. Sustituir la dependencia sin aprobación por la biblioteca estándar. Corregir la validación, el límite de 72 h, el redondeo y la derivación. La prueba que espera 50 % a las 72 h debe exigir 100 %, según HU-RC-21. Se debe volver a ejecutar la especificación y las siete compuertas antes de solicitar otra revisión.

## Hoja de revisión

| N.º | Línea del material del curso | Defecto y riesgo | Detección |
| --- | --- | --- | --- |
| 1 | Código 23 | Entrada de cliente interpolada en shell. Puede habilitar ejecución de comandos. Crítico. | Compuerta 3, Ruff S602, y 4, Bandit B602. |
| 2 | Código 5–8 | La dependencia sugerida no está en la lista aprobada. El fallback altera el comportamiento entre entornos. | Compuerta 6. |
| 3 | Código 11–19 | Falta validar monto, horas y motivo. Una entrada fuera de contrato acaba tratada como válida. | Compuerta 1, cinco casos inválidos. |
| 4 | Código 14 | El operador estricto excluye 72 horas exactas. Devuelve solo 50 % en ese límite. | Compuerta 1, prueba de 72 h. |
| 5 | Código 8 y 20 | Convierte dinero a float y usa un redondeo alternativo que no garantiza mitad hacia arriba. | Compuerta 1, S/ 120.25 al 50 %. |
| 6 | Código 21 | Fija S/ 500 en lugar de usar el límite compartido de S/ 300. Omite supervisión entre ambos umbrales. | Compuerta 1, S/ 300.01 por clima, y compuerta 7. |
| 7 | Pruebas 9–10 | El oráculo acepta 50 % a 72 h. La suite del PR confirma el error de su código. | Comparación humana con la especificación y compuerta 1 independiente. |

El correo de las líneas 11 y 22–23 también amplía el alcance funcional. Ruff y Bandit señalan su implementación insegura. Una notificación implementada con una biblioteca lícita todavía necesitaría revisión de alcance.

## Comparación con la revisión independiente P1

| Comparación | Hallazgo verificado |
| --- | --- |
| Encontrado por ambos | Siete grupos de hallazgos: uso de shell con entrada del cliente, dependencia sin aprobación, validaciones ausentes, borde de 72 h, redondeo, umbral de supervisión y oráculo incorrecto de las pruebas. |
| Solo la IA en la primera lectura | Destacó que S/ 520 supera ambos umbrales y que las pruebas del borrador verifican un solo campo por caso. Separó el uso de float del fallback con round. |
| Solo la revisión principal | Ejecutó las pruebas y vinculó los hallazgos a Ruff S602, Bandit B602 y las compuertas reales de la especificación, dependencias y política compartida. |
| Falsos positivos | Ningún defecto de código confirmado como falso positivo. El borde de 24 h y la comparación estricta para derivar son correctos. La dependencia se marcó como no aprobada tras contrastar la lista. |
| Omisiones de la IA | P1 identificó el umbral de S/ 500 y el límite del ejemplo de S/ 520, pero no propuso una prueba a S/ 300.01. También usó una numeración propia de compuertas, que se sustituyó por la del verificador del curso. |

## Resultado confirmado

| Verificación | Borrador | Implementación |
| --- | --- | --- |
| Pruebas de la especificación | 7/15 | 15/15 |
| Pruebas escritas con el borrador | 3/3 | Se evaluó contra la especificación |
| Cobertura | 94 % | 91 % |
| Complejidad máxima | 6 | 4 |
| Compuertas | 2/7 | 7/7 |

Una cobertura alta indica qué líneas se recorrieron. El borrador mostró que una suite puede tener buena cobertura y aun así detectar varios fallos de negocio. La compuerta de complejidad tampoco contrasta resultados con la especificación.

El borrador se publicó como material del curso. El comentario de revisión se incluyó en la sección «Revisión del borrador didáctico» del PR de implementación. [PR original](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/pull/1) · [Prueba dirigida en la corrección](https://github.com/aaronQuinonez/rutacolca-ag10-grupo5/blob/261eefb/docs/ia/ag15/evidencia/limite-supervision.txt).
