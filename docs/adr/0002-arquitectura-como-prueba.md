# ADR-0002: Convertimos la arquitectura en una prueba con import-linter

- **Estado:** propuesta 
- **Fecha:** 2026-12-31
- **Decisores:** equipo de desarrollo de citas-api (josquil, prin22)


## Contexto
El código heredado (`servicio_citas.py`) mezclaba validación, reglas de negocio, SQL, correo y excepciones HTTP en una sola clase. Para evitar que vuelva a pasar, el proyecto se reorganizó en capas: `api > adaptadores > aplicacion > dominio`. Una regla escrita en un documento no impide que alguien importe `sqlalchemy` en el dominio, y las pruebas unitarias no lo detectan, porque el código seguiría funcionando.

Las dependencias transitivas agravan el problema. En la prueba de fuego E11a, al introducir `smtplib` y `sqlalchemy` en `citas_api.dominio.modelos` (l.3 y l.4), se rompieron dos contratos. Uno fue el del dominio. El otro fue el de los casos de uso, aunque no se tocó `aplicacion/`, porque `citas_api.aplicacion.citas` importa `citas_api.dominio.modelos` (l.5).

Estado actual: import-linter analiza 24 archivos y 32 dependencias, con tres contratos cumplidos (E11b, código de salida 0). Hoy se ejecutan a mano con `lint-imports`. Además pasan `ruff` y las 12 pruebas unitarias en 1,70 s.

Evidencias:
- `docs/evidencias/lab2/E11a_20261231T100253Z.txt`: dos contratos rotos, código 1.
- `docs/evidencias/lab2/E11b_20261231T100412Z.txt`: tres contratos cumplidos, código 0.


## Opciones consideradas
1. **Contratos ejecutables con import-linter** (`layers` y `forbidden`, con `include_external_packages = true`).
2. **Prueba propia con el módulo `ast`**. Recorrer los archivos y comprobar los imports a mano.
3. **Revisión manual** en los PR, apoyada en la documentación de la arquitectura.
4. **No hacer nada**.


## Decisión
Elegimos la opción 1, import-linter, porque ya entiende el grafo completo y detecta las dependencias transitivas. Muestra la cadena exacta hasta el import prohibido, que se lee de abajo arriba. Se configura en `pyproject.toml` en pocas líneas y se ejecuta con un único comando (`lint-imports`).

Descartamos `ast` porque obligaría a mantener nuestro propio analizador, con casos límite como imports relativos, `import` dentro de funciones y resolución transitiva. La revisión manual no habría detectado lo que mostró la E11a: `aplicacion/` no cambia y aun así se rompe el contrato. No hacer nada deja la arquitectura expuesta a degradarse sin que nadie lo note.

Contratos adoptados:
- **Capas:** `api > adaptadores > aplicacion > dominio`.
- **Dominio:** no puede importar `fastapi`, `starlette`, `pydantic`, `sqlalchemy`, `psycopg`, `smtplib` ni `httpx`.
- **Casos de uso:** no pueden importar `fastapi`, `starlette`, `sqlalchemy`, `psycopg` ni `smtplib`.

La configuración y esta ADR se suben juntas en el PR `build: contratos de arquitectura con import-linter`.


## Consecuencias
- **Positivas:**
  - Una dependencia prohibida falla con código de salida 1. Cuando los contratos se ejecuten en `pre-commit` y en el pipeline (Parte I), no llegará ni a la revisión.
  - Se detectan las dependencias transitivas, que una revisión visual no vería.
  - La arquitectura queda documentada como código ejecutable y es la misma para todo el equipo.
- **Negativas (lo que aceptamos pagar):**
  - Hay que mantener los contratos cuando cambien los paquetes o las capas.
  - Añade una dependencia de desarrollo (`import-linter` 2.17). Cuando se integre en `pre-commit` y en el pipeline (Parte I), sumará unos segundos a cada ejecución.
  - El contrato `layers` solo comprueba el orden entre capas, no la tecnología externa. Eso lo cubren los contratos `forbidden`.
  - Riesgo aceptado: que alguien añada excepciones con `ignore_imports` sin justificarlo y vacíe el contrato.
- **Cómo sabremos si nos equivocamos (indicador y umbral):**
  - Excepciones sin justificar: en cada PR se ejecuta `grep -n ignore_imports pyproject.toml`. Umbral: 0 coincidencias, o cada una enlazada a una ADR.
  - Contratos rotos: `lint-imports` debe terminar con código 0 en cada PR. Umbral: 0 contratos rotos. Hoy se comprueba a mano y se automatizará en la Parte I.
  - Número de contratos: si baja de 3 sin una ADR que lo justifique, hay que revisar esta decisión.