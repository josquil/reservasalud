# ADR-0001: Refactorizar `citas-api` mediante separación de responsabilidades e inversión de dependencias

- **Estado:** propuesta
- **Fecha:** 2026-12-29
- **Decisores:** responsable del proyecto, desarrollador y revisor de código

## Contexto

El diagnóstico de calidad realizado en la Parte C ha identificado varios problemas en el servicio `citas-api` que justifican una mejora de su arquitectura:

- La función `reservar` presenta una complejidad ciclomática V(G) = 13, superior al umbral de 10 establecido en el requisito RC-4.
- El análisis del historial de Git muestra que el 80 % de los commits de `servicio_citas.py` corresponde a un único autor, lo que supone un riesgo de concentración del conocimiento (bus factor).
- Se ha identificado una vulnerabilidad de inyección SQL en el método `historial` de `servicio_citas.py`, clasificada por el equipo como High, con CVSS 3.1 de 7,5.
- El diagnóstico inicial de SonarQube Cloud identifica 7 incidencias de seguridad.

Estos resultados evidencian la necesidad de mejorar la separación de responsabilidades, facilitar las pruebas y reducir el acoplamiento entre los componentes.

## Opciones consideradas

1. **Separación de responsabilidades e inversión de dependencias:** organizar el servicio en capas, separar la lógica de negocio del acceso a datos y utilizar abstracciones para reducir el acoplamiento entre componentes.
2. **Arquitectura en capas clásica sin inversión de dependencias:** separar presentación, lógica de negocio y acceso a datos, manteniendo dependencias directas entre las capas.
3. **No realizar la refactorización:** mantener la estructura actual y limitar las actuaciones a corregir defectos y vulnerabilidades puntuales.

## Decisión

Se elige la opción 1: refactorizar `citas-api` mediante separación de responsabilidades e inversión de dependencias.

Esta opción permite reducir el acoplamiento, facilitar las pruebas automatizadas y mejorar la mantenibilidad del servicio. Además, facilita abordar la complejidad de la función `reservar` y aislar el acceso a la base de datos para reducir riesgos de seguridad.

La refactorización se realizará en la Parte G, manteniendo las pruebas de caracterización para comprobar que se conserva el comportamiento existente.

## Consecuencias

### Positivas

- Menor acoplamiento entre la lógica de negocio y el acceso a datos.
- Mayor facilidad para realizar pruebas automatizadas.
- Mejor mantenibilidad y separación de responsabilidades.
- Mayor facilidad para identificar y corregir vulnerabilidades.
- Mejor distribución del conocimiento entre los desarrolladores.

### Negativas (lo que aceptamos pagar)

- Mayor esfuerzo inicial de desarrollo y reorganización del código.
- Necesidad de adaptar las pruebas y revisar los contratos entre componentes.
- Posible aumento temporal del número de archivos y de la complejidad de la estructura del proyecto.

La refactorización requiere pruebas de caracterización previas. No se considerará suficiente disponer únicamente de pruebas de extremo a extremo, porque no permiten comprobar de forma aislada el comportamiento de cada componente.

### Cómo sabremos si nos equivocamos (indicador y umbral)

- **Complejidad ciclomática:** las funciones nuevas o refactorizadas deberán mantener V(G) ≤ 10, comprobado mediante Ruff y la regla C901.
- **Contratos de arquitectura:** deberán existir cero contratos incumplidos en `main`, comprobados mediante `import-linter`.
- **Pruebas de caracterización:** cada operación crítica (reservar cita, cancelar cita y consultar el historial) deberá disponer de al menos una prueba automatizada.
- **Seguridad:** no deberán permanecer vulnerabilidades altas o críticas fuera de los plazos establecidos en la sección 8.
