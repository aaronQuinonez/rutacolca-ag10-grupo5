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
| 6 | Código 21 | Fija S/ 500 en lugar de usar el límite compartido de S/ 300. Omite supervisión entre ambos umbrales. | Compuertas 1 y 7. |
| 7 | Pruebas 9–10 | El oráculo acepta 50 % a 72 h. La suite del PR confirma el error de su código. | Comparación humana con la especificación y compuerta 1 independiente. |

El correo de las líneas 11 y 22–23 también amplía el alcance funcional. Ruff y Bandit señalan su implementación insegura. Una notificación implementada con una biblioteca lícita todavía necesitaría revisión de alcance.

## Comparación con la revisión independiente P1

Codex, en una sesión independiente, detectó los siete grupos de hallazgos. Contó por separado los tres campos sin validar, el uso de float, el redondeo y el fallback. También señaló la falta de aserciones conjuntas y que S/ 520 supera ambos umbrales, por lo que ese ejemplo no discrimina el límite incorrecto por sí solo.

La revisión P1 no produjo falsos positivos de código confirmados. Se conservaron sus descartes sobre las 24 h, el uso de `>` para superar el límite y el diccionario de retorno. Su numeración de compuertas era conceptual y no correspondía al verificador del curso. La tabla usa los números reales y distingue la revisión humana de las señales automáticas. La existencia del paquete sugerido quedó sin afirmar. La lista de aprobación basta para la decisión.

## Resultado confirmado

| Verificación | Borrador | Implementación |
| --- | --- | --- |
| Pruebas de la especificación | 7/15 | 15/15 |
| Pruebas escritas con el borrador | 3/3 | Se evaluó contra la especificación |
| Cobertura | 94 % | 91 % |
| Complejidad máxima | 6 | 4 |
| Compuertas | 2/7 | 7/7 |

Una cobertura alta indica qué líneas se recorrieron. El borrador mostró que una suite puede tener buena cobertura y aun así detectar varios fallos de negocio. La compuerta de complejidad tampoco contrasta resultados con la especificación.
