# RutaColca

El repositorio contiene la prueba de concepto Java 21 del AG-10 y las actividades de soporte en Python 3.12. El paquete `rutacolca/` implementa el cálculo de HU-RC-21.

## Cómo trabajar

1. Lee `specs/hu-rc-21/spec.md`, las pruebas y `rutacolca/politica.py` antes de modificar el cálculo.
2. Escribe primero las pruebas desde la especificación. Comprueba el fallo inicial, implementa el cambio mínimo, vuelve a ejecutar y comprueba la cobertura.
3. Al revisar un PR, coteja cada aserción con la especificación y revisa los bordes de 24 h, 72 h y el límite de autonomía.

## Compuertas

Con Python 3.12, instala las herramientas listadas en `calidad/dependencias_aprobadas.txt` y ejecuta `python calidad/verificar.py rutacolca.reembolso`. El Pull Request debe aprobar las siete compuertas.

## Reglas de HU-RC-21

- Usa `Decimal`, dos decimales y `ROUND_HALF_UP` para el dinero. Convierte entradas decimales a partir de su representación textual.
- Valida monto, horas y motivo antes de calcular. Rechaza entradas fuera del contrato mediante `ValueError`.
- Importa `LIMITE_AGENTE` y `MOTIVOS` desde `rutacolca.politica`.
- Mantén el cálculo puro. Las notificaciones, la red, los archivos, los comandos de shell y el pago quedan fuera de la función.
- Limita las dependencias a la biblioteca estándar y a los paquetes aprobados por el equipo.
- Usa datos ficticios para las pruebas y evita credenciales o datos personales en el repositorio.
