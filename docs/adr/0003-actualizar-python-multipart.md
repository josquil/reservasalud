# ADR-0003: Actualizamos python-multipart a 0.0.30

- **Estado:** aceptada
- **Fecha:** 2026-12-31
- **Decisores:** equipo de desarrollo de citas-api (josquil, prin22)


## Contexto
Trivy detectó 4 CVE de gravedad alta en `python-multipart==0.0.17` en G1, en el PR #26 (run 52958954353). El filtro de Trivy es HIGH y CRITICAL. El plan de ACS (§8) da 7 días para corregir una vulnerabilidad High.

Los CVE son:
- CVE-2024-53981: denegación de servicio por saltos de línea previos a la primera frontera. Corregido en 0.0.18.
- CVE-2026-24486: salto de ruta con las opciones no predeterminadas `UPLOAD_DIR` y `UPLOAD_KEEP_FILENAME=True`. Corregido en 0.0.22.
- CVE-2026-42561: denegación de servicio por cabeceras de parte sin límite. Corregido en 0.0.27.
- CVE-2026-53539: coste cuadrático al buscar separadores. Corregido en 0.0.30.

La dependencia no es transitiva: `requirements.in` la fija directamente en la línea 10, con el comentario de que se añadió para subir justificantes médicos, una funcionalidad aplazada. En `requirements.txt` aparece en la línea 35.

Comprobación de uso (antes de decidir):
- `grep -rn "multipart\|Form\|UploadFile" src`: sin resultados; ningún módulo la usa.
- `pip show python-multipart | grep -i required-by`: sin resultados; ningún paquete la usa.

Evidencias: `docs/evidencias/lab2/E13a_20261231T123158Z.txt` (Trivy con los 4 CVE) y `docs/evidencias/lab2/E13b_20261231T123315Z.txt` (tras la corrección).


## Opciones consideradas
1. **Actualizar** `python-multipart` a 0.0.30.
2. **Eliminar** la dependencia, porque la funcionalidad que la motivó está aplazada.
3. **Aceptar el riesgo** y mantener 0.0.17.


## Decisión
Elegimos la opción 1, actualizar a la versión 0.0.30, porque es el cambio mínimo necesario y ya está verificado. Las versiones que corrigen los cuatro CVE son la 0.0.18, la 0.0.22, la 0.0.27 y la 0.0.30, así que la 0.0.30 cierra todos a la vez. No eliminamos la dependencia ahora porque la funcionalidad de justificantes médicos está aplazada, pero no descartada. Antes de la entrega preferimos un cambio mínimo y verificado a retirar una dependencia que probablemente haya que volver a añadir. Descartamos aceptar el riesgo porque la gravedad es alta, el plan fija 7 días y existe corrección. El cambio se hizo a mano en dos archivos, `requirements.in` (línea 10) y `requirements.txt` (línea 35), sin regenerarlos con `pip-compile`, y tras él las pruebas dan 42 passed.


## Consecuencias
- **Positivas:**
  - Se cierran los 4 CVE de gravedad alta dentro del plazo de 7 días del plan.
  - El cambio es pequeño y las 42 pruebas pasan.
- **Negativas (lo que aceptamos pagar):**
  - Mantenemos una dependencia que hoy no se usa, porque la funcionalidad de justificantes está aplazada. A medio plazo, la mejor corrección sería eliminarla cuando se decida el futuro de esa funcionalidad.
  - Los dos archivos se editaron a mano. Como la versión también está fijada en `requirements.in`, un `pip-compile` futuro debería reproducir 0.0.30.
- **Cómo sabremos si nos equivocamos (indicador y umbral):**
  - Trivy con filtro HIGH,CRITICAL no debe marcar `python-multipart`. Umbral: 0 hallazgos (E13b).
  - Las pruebas deben seguir pasando. Umbral: 42 passed.
  - Si se retoma la funcionalidad de justificantes, hay que revisar esta ADR y volver a pasar Trivy antes de fusionar.
