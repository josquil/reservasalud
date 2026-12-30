He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E020


<!--
Si usáis IA: borrad la línea «No he usado IA.» y copiad el bloque de abajo una vez por cada uso,
numerando las entradas (## Entrada 1, ## Entrada 2…). La entrada de ejemplo sin tocar no cuenta.
Los siete campos son obligatorios; si fue solo como tutor o para la ortografía, escribid
«no aplica» en «Código recibido» y en «Evidencia de ejecución».

## Entrada: Parte F, revisión de código con IA

- Herramienta: Perplexity
- Prompt: Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño SOLID, seguridad, pruebas y estilo.
- Código recibido: no aplica (solo comentarios de revisión; no copié código)
- Dónde lo usé: Parte F, `docs/revision-estructural.md` y `docs/evidencias/lab2/E8_revision-ia.md`
- Propósito: comparar la revisión de la IA con la mía y auditar sus comentarios
- Qué hace: (escribe aquí con tus palabras: la IA revisó `servicio_citas.py` y propuso 29 puntos; los comprobé uno a uno con el código, Ruff y un script)
- Evidencia de ejecución: salidas de `ruff check src --select B904` y `python3 /tmp/prueba_fechas.py`, y la tabla de `docs/revision-estructural.md`
