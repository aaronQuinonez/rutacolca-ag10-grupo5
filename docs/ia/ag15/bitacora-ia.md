# AG-15 · Bitácora de IA

## Solicitudes y verificación

| Paso | Asistente y solicitud | Qué se verificó |
| --- | --- | --- |
| P1 · Segunda revisión | Codex gpt-6.3-astra en una sesión independiente. «Actúa como revisor senior de Python orientado a TDD. Revisa estáticamente el borrador didáctico según HU-RC-21. Enumera defectos con línea, severidad, riesgo y compuerta. Separa falsos positivos. No ejecutes el código, no propongas cargas de ataque y no reescribas el código». Se adjuntaron la historia, el borrador y las pruebas del curso. | Se cotejaron los siete grupos de hallazgos con el código. Se corrigió la correspondencia entre la clasificación de P1 y las siete compuertas efectivas. |
| P2 · Implementación | Codex, en la sesión de trabajo del repositorio. La solicitud del usuario fue ejecutar las actividades 15 y 16 según sus casos prácticos. Para HU-RC-21 se aplicaron estas condiciones de la especificación: calcular de forma pura con Decimal y ROUND_HALF_UP, validar entradas y reutilizar LIMITE_AGENTE y MOTIVOS. | Se probó primero el borrador contra la suite del curso. La primera implementación ejecutada pasó 15/15 pruebas y 7/7 compuertas. |
| P3 · Corrección posterior | Análisis de Claude compartido por el usuario. Solicitó una prueba que distinga los umbrales, una comparación explícita, tiempos y asistente utilizado, y enlaces de evidencia. Codex aplicó los cambios al AG-15. | S/ 300.01 produce un fallo de derivación en el borrador y pasa en la implementación. La suite corregida conserva 15 pruebas. Se añadieron enlaces verificables. |

## Correcciones y tiempos

- **Correcciones registradas durante el desarrollo inicial.** Un ajuste a la revisión de P1 para usar la numeración de las compuertas del curso. Cero ciclos de corrección motivados por fallos de la implementación en la suite oficial. El borrador didáctico se evaluó como línea base aparte.
- **Corrección posterior.** Cuatro observaciones recibidas. Una cambió el criterio de aceptación y su prueba. Las otras tres precisaron la comparación, la bitácora y las referencias.
- **Tramo de implementación.** 9 min 55 s entre el commit de pruebas `a9b9f03` (17:13:11) y el commit de implementación `46b64a9` (17:23:06). Es tiempo transcurrido, incluye verificación y no mide dedicación humana.
- **Segunda revisión P1.** Aproximadamente 45 s, desde el inicio de la sesión independiente a las 17:20:53 hasta el guardado de la respuesta a las 17:21:38. Registro del 13/12/2026, hora de Lima.
- **Tiempo humano del grupo.** Sin medición. Los tiempos de pytest y CI se registran por separado como evidencia de ejecución.
