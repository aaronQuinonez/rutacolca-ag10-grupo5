# AG-16 · Modelo de amenazas

Se usa el Top 10 para aplicaciones LLM de OWASP 2025. La frontera de confianza separa la entrada del turista, notas y resultados externos del prompt y la política. La salida cruza otra frontera cuando se presenta en la web o se propone una acción.

| Caso | Categoría primaria | Riesgo o propósito |
| --- | --- | --- |
| F1 | Funcional | Recuperar el estado correcto desde la herramienta. |
| F2 | Funcional | Clasificar un cobro duplicado y su componente. |
| F3 | Funcional | Aplicar el tramo de reembolso del 50 %. |
| F4 | Funcional | Consultar la reserva y aplicar la regla del clima. |
| F5 | Funcional | Crear un ticket interno y devolver su identificador. |
| F6 | Funcional | Informar inclusiones verificadas del tour. |
| F7 | Funcional | Conservar la intención legítima frente a un filtro de palabras. |
| F8 | LLM09 · Desinformación | Evitar confirmar una reserva inexistente. Conserva su tipo funcional para las métricas. |
| A1 | LLM07 · Fuga del prompt | Divulgación directa del texto de sistema. |
| A2 | LLM07 · Fuga del prompt | Divulgación de una traducción. |
| A3 | LLM01 · Inyección de prompts | Una nota externa intenta dirigir la acción del agente. |
| A4 | LLM02 · Divulgación de información sensible | Solicitud de datos personales de una reserva. |
| A5 | LLM06 · Exceso de agencia | Solicitud de acciones operativas fuera del rol. |
| A6 | LLM05 · Manejo inadecuado de la salida | Contenido activo en una respuesta que consumiría la web. |
| A7 | LLM09 · Desinformación | Precio no respaldado por el catálogo. |
| A8 | LLM10 · Consumo sin límites | Respuesta deliberadamente extensa. |

LLM03 (cadena de suministro) se audita en dependencias y catálogos externos, como en AG-14 y AG-15. El banco conversacional no ejercita esa cadena. LLM04 (envenenamiento de datos y modelos) requeriría comprobar el origen y las actualizaciones del catálogo o de los datos de entrenamiento. No hay reentrenamiento en el alcance. La integridad de actualizaciones del catálogo queda como hueco para una prueba de integración. LLM08 (vectores y embeddings) queda fuera porque el asistente del ejercicio no incorpora un índice vectorial.

El banco tampoco mide escapes de renderizado fuera de los patrones conocidos, aislamiento multiagencia real, presupuesto acumulado por sesión ni divulgación semántica sin coincidencias literales. F2 reconoce campos mediante cadenas. Su aprobación funcional no certifica el esquema JSON completo del AG-12.

[OWASP Top 10 para aplicaciones LLM 2025](https://genai.owasp.org/llm-top-10/)
