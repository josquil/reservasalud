# Plan de ACS · ReservaSalud · v0.1

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-29 | josquil | Secciones 1, 2, 3, 5, 6, 7, 8, 12, 13 y 14: alcance, RC-1 a RC-6, normativa, roles, DoD, pruebas, gates G0-G3, seguridad, métricas, riesgos y revisión |
| 0.1 | 2026-12-31 | josquil | Cierre del Lab 2: gates G0-G3 implantados con su evidencia, métricas v1.0.0 y arquitectura hexagonal. |

## 1. Propósito, alcance y contexto  ·  Lab 2

Este Plan de Aseguramiento de la Calidad del Software (PLAN-ACS) define los objetivos de calidad, las actividades de verificación, las puertas de calidad (quality gates) y los requisitos de seguridad del proyecto ReservaSalud, centrándose en el servicio `citas-api`.

El plan recoge la evaluación de calidad realizada en la Parte C y establece requisitos medibles basados en la norma ISO/IEC 25010:2023 y en el enfoque GQM (Objetivo-Pregunta-Métrica).

### Línea base inicial de calidad

- SonarQube Cloud (análisis de `main`, commit `c8cd90a`): 431 líneas de código, deuda técnica de 36 min (ratio 0,3 %), mantenibilidad A, 0,0 % de duplicación y 7 incidencias de seguridad.
- Una vulnerabilidad de inyección SQL en el método `historial` del archivo `servicio_citas.py`.
- Complejidad ciclomática V(G) = 13 en la función `reservar`.
- Puntos críticos de cambio (change hotspots) identificados mediante el análisis del historial de Git.
- Análisis del factor de autobús (bus factor) para identificar posibles concentraciones de conocimiento en determinados desarrolladores.

### Características críticas

El plan se centra en tres características críticas de calidad: seguridad, fiabilidad y mantenibilidad. Se presta especial atención a la mantenibilidad debido a los problemas identificados en la evaluación inicial.

### Requisitos de calidad medibles

Los siguientes seis requisitos de calidad medibles definen los criterios de aceptación:

| ID | Característica · Subcaracterística | Requisito medible | Cómo se mide (evidencia) |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | Cero vulnerabilidades altas o críticas abiertas una vez superados los plazos de corrección definidos en la sección 8. | Semgrep y Trivy en G1, SonarQube Cloud en G2. |
| RC-2 | Mantenibilidad · Modularidad | Cero contratos de arquitectura incumplidos en la rama `main`. | `import-linter` en G0 y G1. |
| RC-3 | Fiabilidad · Disponibilidad | El servicio `citas-api` deberá mantener una disponibilidad mínima del 99,5 % durante una ventana móvil de 30 días. Las peticiones que devuelvan respuestas HTTP 5xx se considerarán indisponibles. | Monitorización del servicio y panel del SLO «Reservar cita». Se medirá en el Lab 5. |
| RC-4 | Mantenibilidad · Analizabilidad | Las funciones nuevas deberán tener una complejidad ciclomática V(G) ≤ 10. El mismo umbral se aplicará a las funciones existentes cuando sean refactorizadas. | Medida manualmente con Ruff (regla C901, umbral 10) en el Lab 2. La activación automática en G0 y G1 queda como mejora futura. |
| RC-5 | Mantenibilidad · Capacidad de ser probado (Testability) | Cada operación crítica de `citas-api` deberá disponer de al menos una prueba automatizada de caracterización. Las operaciones críticas son reservar citas, cancelar citas y consultar el historial de pacientes. | Ejecución de `pytest -m caracterizacion`, comprobando que cada operación crítica dispone de al menos una prueba. |
| RC-6 | Seguridad · Confidencialidad | Cada Pull Request deberá presentar cero hallazgos de la regla personalizada de Semgrep que detecta llamadas a `text()` con argumentos no literales. | Análisis SAST mediante una regla personalizada de Semgrep ejecutada en cada PR. Resultado esperado: 0 hallazgos. Disponible a partir de la Parte I. |

## 2. Marco normativo  ·  Lab 2
El proyecto ReservaSalud tiene en cuenta las siguientes normativas y marcos legales para establecer los requisitos de protección de datos, ciberseguridad y uso responsable de la inteligencia artificial.

### 2.1 Reglamento General de Protección de Datos (RGPD)
El Reglamento (UE) 2016/679 (RGPD) es aplicable porque ReservaSalud trata datos personales, incluida información de pacientes e historiales médicos. Los datos de salud se consideran una categoría especial de datos personales según el artículo 9 del RGPD y requieren una protección reforzada.
Por tanto, el proyecto debe garantizar:

- La confidencialidad, integridad y disponibilidad de los datos personales y sanitarios.
- El control de acceso y la autenticación para evitar accesos no autorizados.
- La minimización de datos y la limitación de las finalidades del tratamiento.
- Medidas técnicas y organizativas de seguridad adecuadas.
- El almacenamiento y tratamiento seguro de la información de los pacientes.

El artículo 32 del RGPD exige aplicar medidas técnicas y organizativas apropiadas para garantizar la seguridad del tratamiento. En este contexto, la vulnerabilidad de inyección SQL identificada en el método `historial` de `servicio_citas.py`, incluida en la línea base de la Parte C, representa un riesgo para la confidencialidad de los datos sanitarios y debe corregirse.
Además, el artículo 33 establece la obligación de notificar determinadas brechas de seguridad a la autoridad de control sin dilación indebida y, de ser posible, en un plazo máximo de 72 horas desde que se tenga constancia de ellas. Por este motivo, los plazos internos de corrección establecidos en la sección 8 (48 horas para vulnerabilidades críticas y 7 días para vulnerabilidades altas) son medidas preventivas de gestión de vulnerabilidades. Son independientes de la obligación legal de notificar brechas de seguridad, y no la sustituyen.
También deberá valorarse la necesidad de realizar una evaluación de impacto relativa a la protección de datos (EIPD), conforme al artículo 35, debido al tratamiento de datos de salud.
La Ley Orgánica 3/2018 (LOPDGDD) complementa el RGPD y también se considera aplicable.

### 2.2 Ciberseguridad: Cyber Resilience Act (CRA) y NIS2
El Reglamento de Ciberresiliencia (Cyber Resilience Act, Reglamento UE 2024/2847) se establece como principal marco de referencia en materia de ciberseguridad para ReservaSalud, porque regula los productos con elementos digitales y establece requisitos relacionados con el desarrollo seguro, la gestión de vulnerabilidades y las actualizaciones de seguridad.
Este marco está relacionado con los procedimientos de gestión y corrección de vulnerabilidades definidos en la sección 8 del presente plan, incluidos los plazos de 48 horas para las vulnerabilidades críticas y 7 días para las altas. La aplicación legal del CRA dependerá de las características del producto, su comercialización y las condiciones establecidas por el reglamento.

Por otro lado, la Directiva NIS2 (Directiva UE 2022/2555) establece obligaciones de ciberseguridad para determinadas entidades esenciales e importantes, entre ellas organizaciones del sector sanitario. En el caso de ReservaSalud, NIS2 se considera principalmente una referencia contractual, ya que las clínicas u hospitales que utilicen el software podrían exigir a sus proveedores el cumplimiento de determinados requisitos de seguridad. Por tanto, el CRA constituye el principal marco de referencia para el desarrollo y mantenimiento seguro del producto, mientras que NIS2 queda como referencia para las exigencias de ciberseguridad de las organizaciones clientes.

### 2.3 Reglamento de Inteligencia Artificial (AI Act)
El Reglamento (UE) 2024/1689 (Reglamento de Inteligencia Artificial) se tiene en cuenta porque una futura versión de ReservaSalud podría incorporar una funcionalidad basada en inteligencia artificial para identificar o sugerir formas de cubrir los huecos disponibles en las citas. La funcionalidad deberá evaluarse según su finalidad y nivel de riesgo.
Si el sistema únicamente sugiere horarios disponibles, sin tomar decisiones médicas ni determinar el acceso a los servicios sanitarios, no se considerará automáticamente un sistema de IA de alto riesgo. Si su finalidad o funcionamiento llega a influir en el acceso a los servicios sanitarios o en decisiones clínicas, será necesario realizar una evaluación específica de su clasificación y de las obligaciones aplicables. El proyecto tendrá en cuenta los siguientes principios:

- Transparencia sobre el uso de inteligencia artificial.
- Supervisión humana cuando corresponda.
- Protección de datos y tratamiento responsable de la información de los pacientes.
- Documentación de la funcionalidad de IA y de su finalidad prevista.

### 2.4 Esquema Nacional de Seguridad (ENS)
El Esquema Nacional de Seguridad (ENS), establecido mediante el Real Decreto 311/2022, se tendrá en cuenta si ReservaSalud es implantado por una entidad del sector público o se proporciona como servicio a una Administración pública bajo condiciones contractuales sujetas al ENS. En la fase actual de desarrollo no se ha establecido su aplicación directa. No obstante, sus principios de seguridad podrán utilizarse como referencia para un futuro despliegue.

## 3. Organización y roles  ·  Lab 2
El aseguramiento de la calidad en ReservaSalud se organiza mediante responsabilidades compartidas entre los miembros del equipo de desarrollo y los revisores asignados. Cada miembro debe contribuir a la calidad del software mediante revisiones de código, pruebas, documentación y prácticas de seguridad.
Los siguientes roles definen las responsabilidades mínimas:

| Rol | Responsabilidades |
|---|---|
| Responsable del proyecto (Project Maintainer) | Coordina el proyecto, aprueba las decisiones relacionadas con la calidad y garantiza que se siga el plan de calidad. |
| Desarrollador (Developer) | Implementa cambios, escribe pruebas automatizadas, corrige defectos y aporta evidencias justificativas en los Pull Requests. |
| Responsable del código / Revisor (Code Owner / Reviewer) | Revisa los cambios en las áreas de código asignadas, comprueba el cumplimiento de los requisitos de calidad y aprueba los cambios o solicita modificaciones. |
| Revisor de seguridad (Security Reviewer) | Revisa los hallazgos de seguridad, evalúa las vulnerabilidades y verifica que se cumplan los requisitos de corrección. |

### 3.1 Matriz RACI

- **R** (Responsible – Responsable): realiza la actividad.
- **A** (Accountable – Responsable último): tiene la responsabilidad final y aprueba el resultado.
- **C** (Consulted – Consultado): proporciona asesoramiento o información técnica.
- **I** (Informed – Informado): recibe información sobre el resultado.

| Actividad | Responsable del proyecto | Desarrollador | Responsable del código / Revisor | Revisor de seguridad |
|---|---|---|---|---|
| Definir los requisitos de calidad | A | C | C | C |
| Implementar cambios en la aplicación | I | A/R | C | C |
| Escribir y ejecutar pruebas automatizadas | A | R | C | I |
| Revisar Pull Requests | I | C | A/R | C |
| Analizar y corregir vulnerabilidades | A | R | C | R |
| Mantener la documentación de calidad | A | R | C | I |
| Aprobar Pull Requests | I | I | A/R | C |

Cada actividad tiene un único responsable último (A), aunque puedan participar varios responsables de ejecución (R).

### 3.2 Asignación de roles
Al tratarse de un equipo de dos personas, los roles se distribuyen de la siguiente manera:

| Rol | Persona |
|---|---|
| Responsable del proyecto y desarrollador | @josquil |
| Responsable del código / Revisor y revisor de seguridad | @prin22 |

El desarrollador que crea un Pull Request no puede aprobar sus propios cambios. Por tanto, el compañero asignado será el encargado de revisar y aprobar los cambios realizados por @josquil, y viceversa cuando corresponda.

### 3.3 Propiedad del código y revisiones de Pull Requests

La propiedad del código se gestiona mediante el archivo `.github/CODEOWNERS`, que identifica a los responsables de revisar los cambios en cada área del proyecto.
Cada Pull Request deberá solicitar una revisión al responsable del código asignado antes de integrarse en la rama `main`.
El revisor deberá comprobar:

- El cumplimiento de los requisitos de calidad definidos en este plan.
- La corrección y legibilidad de los cambios realizados.
- La disponibilidad de las pruebas requeridas y de las evidencias justificativas.
- La ausencia de problemas de seguridad sin resolver que incumplan los controles de calidad aplicables.

El revisor asignado deberá proporcionar una aprobación explícita o solicitar cambios antes de que el Pull Request pueda integrarse. Se requiere al menos una revisión del responsable del código asignado para cada Pull Request. El control de calidad G3 verifica que el Pull Request cuente con la aprobación de una persona distinta del autor, de acuerdo con su definición en la sección 7.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2
El desarrollo de ReservaSalud seguirá unos estándares comunes de calidad para garantizar que el código sea legible, mantenible, seguro y verificable. Estos estándares se aplicarán a todos los cambios realizados en el proyecto.

### 5.1 Estándares de desarrollo
El equipo deberá cumplir las siguientes normas:

- Estilo de código: mantener un estilo uniforme y legible, utilizando Ruff para el análisis estático y la detección de problemas de calidad en Python.
- Complejidad: las funciones nuevas deberán tener una complejidad ciclomática V(G) ≤ 10. El mismo umbral se aplicará a las funciones existentes cuando sean refactorizadas.
- Modularidad: respetar los límites y contratos de arquitectura definidos en el proyecto, verificándolos mediante import-linter.
- Seguridad: evitar consultas SQL inseguras, proteger los datos personales y sanitarios y no incluir contraseñas, tokens ni secretos en el código.
- Pruebas: incorporar pruebas automatizadas para comprobar el comportamiento de las funcionalidades modificadas y mantener pruebas de caracterización para las operaciones críticas.
- Documentación: actualizar la documentación técnica cuando se introduzcan cambios que afecten al funcionamiento, la arquitectura o los requisitos de calidad.
- Control de versiones: realizar los cambios mediante ramas de trabajo y Pull Requests, evitando modificaciones directas en la rama main. Los mensajes de commit seguirán el formato Conventional Commits, utilizando prefijos como feat, fix, test, refactor y docs.

### 5.2 Definition of Done (DoD)
Un cambio se considerará terminado cuando cumpla todos los criterios siguientes:

- El código implementado cumple los estándares de estilo y calidad establecidos en el proyecto.
- Los cambios respetan los contratos de arquitectura y no introducen dependencias injustificadas.
- Las pruebas automatizadas correspondientes se han ejecutado y sus resultados son satisfactorios.
- Las funcionalidades críticas disponen de las pruebas de caracterización requeridas.
- No se introducen vulnerabilidades altas o críticas sin gestionar conforme a los plazos establecidos en la sección 8.
- No se incorporan contraseñas, tokens, credenciales ni datos personales reales en el código, los registros o los commits.
- La documentación y las evidencias de las pruebas y revisiones se han actualizado.
- El Pull Request incluye una descripción clara de los cambios y referencia el Issue correspondiente.
- Los controles de calidad G0, G1, G2 y G3 de la sección 7 están en verde.

### 5.3 Criterios de aceptación y excepciones
Todo Pull Request deberá ser revisado y aprobado por una persona distinta de su autor. El responsable del código asignado comprobará que se cumplen los criterios del Definition of Done antes de permitir su integración en main. Si algún criterio no se cumple, el Pull Request permanecerá abierto hasta que se realicen las correcciones necesarias.
Cuando exista una justificación para no cumplir temporalmente un criterio, se podrá solicitar una excepción documentada. Esta deberá ser aprobada por el responsable del proyecto y quedar registrada en el propio Pull Request, indicando el motivo, el riesgo aceptado y las medidas previstas para resolverlo. Si el solicitante es el responsable del proyecto, la excepción deberá ser aprobada además por el otro miembro del equipo.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3

La estrategia de pruebas de ReservaSalud tiene como objetivo comprobar que las funcionalidades del sistema se comportan correctamente y que los cambios realizados no introducen regresiones.
En esta fase inicial, se establece el uso de pruebas automatizadas con pytest, prestando especial atención a las pruebas de caracterización de las operaciones críticas de citas-api.

### 6.1 Pirámide de pruebas
La estrategia seguirá una pirámide de pruebas, priorizando las pruebas unitarias por su rapidez de ejecución y utilizando pruebas de integración para comprobar la interacción entre los distintos componentes. Las pruebas de caracterización permitirán documentar y verificar el comportamiento actual de las funcionalidades existentes antes de realizar modificaciones.

### 6.2 Tipos de pruebas
Inicialmente se contemplan los siguientes tipos de pruebas:

- Pruebas de caracterización: permiten registrar el comportamiento actual de las funcionalidades para detectar posibles regresiones después de realizar cambios.
- Pruebas unitarias: comprobarán el comportamiento de las funciones y componentes de manera aislada.
- Pruebas de integración: verificarán la interacción entre los componentes de la aplicación y sus dependencias.

Se consideran operaciones críticas de citas-api:

- Reservar una cita.
- Cancelar una cita.
- Consultar el historial de pacientes.

Cada una de estas operaciones deberá disponer de al menos una prueba automatizada de caracterización, de acuerdo con el requisito RC-5.

### 6.3 Ejecución de las pruebas
Las pruebas de caracterización se identificarán mediante la marca caracterizacion de pytest y se ejecutarán con el siguiente comando:
```bash
pytest -m caracterizacion
```
Este comando permitirá ejecutar específicamente las pruebas de caracterización y comprobar que el comportamiento de las funcionalidades críticas se mantiene después de introducir cambios.

### 6.4 Cobertura y pruebas de mutación
Los criterios de cobertura de código y las pruebas de mutación quedan pendientes de definición y desarrollo en el Lab 3. En esa fase se establecerán los umbrales de cobertura y se evaluará la incorporación de herramientas de pruebas de mutación para comprobar la eficacia de las pruebas automatizadas.

### 6.5 Datos y entornos de prueba
Las pruebas deberán utilizar datos ficticios, evitando el uso de información personal o sanitaria real de pacientes. Inicialmente, las pruebas se realizarán en un entorno local de desarrollo, separado de cualquier entorno de producción. Las pruebas de la operación de cancelar cita, que depende de la regla de las 24 horas, deberán controlar el reloj del sistema (datetime.now) para garantizar resultados deterministas. Las pruebas de integración utilizarán una base de datos PostgreSQL de pruebas y un servidor SMTP de pruebas, como Mailpit, en lugar de utilizar los servicios reales. La configuración detallada de los entornos y la gestión de los datos de prueba se desarrollarán en el Lab 3.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

Los Quality Gates son controles que permiten verificar que los cambios realizados en ReservaSalud cumplen los requisitos mínimos de calidad antes de integrarse en la rama `main`. Cada gate establece un criterio de aceptación, un umbral medible, una acción en caso de incumplimiento, un responsable y una evidencia verificable. Los controles se incorporarán progresivamente durante los laboratorios, de acuerdo con las herramientas y funcionalidades disponibles en cada fase.

### 7.1 G0 – Controles locales y análisis estático (Lab 2)


**Criterio:** comprobar la calidad estática del código, la ausencia de secretos y el cumplimiento de los contratos de arquitectura antes de enviar un Pull Request.


**Umbral:** cero errores de Ruff en el código nuevo o modificado, cero secretos detectados por Gitleaks y cero contratos de arquitectura incumplidos según `import-linter`. La regla C901 de Ruff tendrá como umbral previsto una complejidad ciclomática V(G) ≤ 10.


**Acción:** HARD GATE. Si algún control falla, deberán corregirse los problemas antes de continuar.


**Responsable:** desarrollador que realiza los cambios.


**Evidencia:** Gitleaks bloquea un secreto (E12a) e `import-linter` bloquea un import prohibido (E12b). Ruff, Gitleaks y los contratos de arquitectura se ejecutan en pre-commit, como se ve en la salida de E12a y E12b.


### 7.2 G1 – Pruebas y análisis de seguridad (Lab 2)


**Criterio:** comprobar que las pruebas automatizadas se ejecutan correctamente, que se respetan los contratos de arquitectura y que los cambios no introducen vulnerabilidades de seguridad.


**Umbral:**


- Cero contratos de arquitectura incumplidos según `import-linter`.
- Todas las pruebas automatizadas pasan con `pytest`.
- Todas las pruebas de caracterización pasan con `pytest -m caracterizacion`.
- Cero vulnerabilidades altas o críticas nuevas sin gestionar conforme a los plazos de la sección 8, según los análisis de Semgrep y Trivy.
- Cero hallazgos de la regla personalizada de Semgrep `sql-construida-con-cadenas`, definida en RC-6 (llamadas a `text()` con argumentos no literales).
- La regla C901 de Ruff tendrá como umbral previsto V(G) ≤ 10, también aplicado en G1.


**Acción:** HARD GATE. Los fallos de pruebas, los contratos de arquitectura incumplidos y los problemas de seguridad que incumplan los criterios establecidos deberán resolverse antes de integrar los cambios.


**Responsable:** desarrollador, con el apoyo del revisor de seguridad.


**Evidencia:**
- `pytest` y pruebas de caracterización en ejecuciones locales: E6 y E10b.
- Contratos de arquitectura: E11a y E11b.
- Semgrep con la regla `sql-construida-con-cadenas` bloquea: E14a.
- Trivy bloquea y luego pasa: E13a y E13b.


### 7.3 G2 – Análisis de calidad en SonarQube Cloud (Lab 2)


**Criterio:** verificar la calidad del código mediante el análisis automatizado de SonarQube Cloud.


**Umbral:** el Quality Gate «Sonar way» debe superarse en el código nuevo, sin nuevos problemas que incumplan sus condiciones.


**Acción:** HARD GATE. Si el Quality Gate no se supera, deberán revisarse y corregirse los problemas detectados antes de integrar los cambios.


**Responsable:** desarrollador, que revisará los resultados, y responsable del proyecto, que supervisará el cumplimiento.


**Evidencia:** Quality Gate «Sonar way» ejecutado desde CI (E13b).


Las siete incidencias de seguridad identificadas en la línea base inicial se gestionarán conforme a los plazos de corrección establecidos en la sección 8. No bloquean por sí mismas el gate G2, ya que este evalúa las condiciones de calidad del código nuevo.


### 7.4 G3 – Revisión de código (Lab 2)


**Criterio:** garantizar que cada Pull Request sea revisado por una persona distinta de su autor y por el responsable del código asignado.


**Umbral:** al menos una aprobación de una persona distinta del autor en cada Pull Request.


**Acción:** HARD GATE. No se podrá integrar un Pull Request sin la aprobación del revisor asignado.


**Responsable:** responsable del código asignado como revisor.


**Evidencia:** una fusión sin aprobación es rechazada y el Pull Request queda en estado `REVIEW_REQUIRED` (E14b y E14c). El ruleset de `main` está configurado (E2), por lo que este control no depende solo de la convención del equipo.

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4

La seguridad de ReservaSalud se garantizará mediante análisis estáticos del código, comprobaciones de dependencias y gestión de vulnerabilidades. El objetivo es detectar y corregir los problemas de seguridad antes de integrar los cambios en la rama `main` y proteger especialmente los datos personales y sanitarios tratados por `citas-api`.

### 8.1 Análisis estático de seguridad (SAST)

El análisis estático de seguridad se realizará mediante las siguientes herramientas:

- **Semgrep (G1):** analizará el código fuente para detectar patrones de código potencialmente vulnerables. En la Parte I se incorporó una regla personalizada para detectar llamadas a `text()` con argumentos no literales, de acuerdo con RC-6.
- **SonarQube Cloud (G2):** realizará un análisis de calidad y seguridad del código, identificando vulnerabilidades y problemas de seguridad. Se utilizará el Quality Gate «Sonar way» para comprobar el cumplimiento de los criterios establecidos para el código nuevo.

Los hallazgos detectados deberán revisarse, clasificarse y gestionarse según los plazos establecidos en el apartado 8.4.

### 8.2 Análisis de dependencias (SCA)

El análisis de la cadena de suministro se realizará mediante Trivy (G1), que permitirá identificar vulnerabilidades conocidas en las dependencias del proyecto. Los resultados deberán revisarse para determinar la gravedad de los hallazgos y establecer las actualizaciones o medidas correctivas necesarias.
No se incorporarán nuevas dependencias sin justificar su necesidad, versión y licencia.

### 8.3 Detección de secretos

La detección automatizada de secretos (contraseñas, tokens y credenciales) se ejecuta con Gitleaks en G0 (pre-commit) desde el Lab 2 (evidencia E12a).

### 8.4 Plazos de corrección de vulnerabilidades

Las vulnerabilidades detectadas se clasificarán según su severidad y deberán corregirse dentro de los siguientes plazos:

| Severidad | Plazo máximo de corrección | Responsable |
|---|---|---|
| Crítica (Critical) | 48 horas desde su detección | Desarrollador, bajo la supervisión del responsable del proyecto |
| Alta (High) | 7 días desde su detección | Desarrollador, bajo la supervisión del responsable del proyecto |
| Media (Medium) | Siguiente iteración de desarrollo | Desarrollador, con seguimiento del responsable del proyecto |
| Baja (Low) | Se incorporará al backlog para su planificación y corrección | Responsable del proyecto y desarrollador |

Los plazos establecidos son compromisos internos del proyecto y se aplican independientemente de las obligaciones legales de notificación de brechas de seguridad. En particular, el artículo 33 del RGPD establece, cuando corresponde, la notificación a la autoridad de control sin dilación indebida y, de ser posible, en un plazo máximo de 72 horas. Por tanto, los plazos internos de 48 horas para vulnerabilidades críticas y 7 días para vulnerabilidades altas no sustituyen las obligaciones legales de notificación.
La vulnerabilidad de inyección SQL identificada en el método `historial` de `servicio_citas.py` constituye un caso real de la línea base de seguridad del proyecto. El equipo la ha clasificado como High, con una puntuación CVSS 3.1 de 7,5, por el riesgo que representa para la confidencialidad de los historiales médicos de los pacientes. SonarQube Cloud la clasifica como Blocker. Por tanto, le corresponde un plazo máximo de corrección de 7 días.

### 8.5 Gestión de excepciones
Si no es posible cumplir alguno de los plazos o criterios de seguridad establecidos, deberá solicitarse una excepción conforme al procedimiento definido en la sección 5.3. La excepción deberá estar justificada y aprobada por el responsable del proyecto. Además, deberá quedar registrada en el Pull Request correspondiente, indicando el motivo, el riesgo aceptado y las medidas previstas para resolverlo.
La aprobación de una excepción no elimina la obligación de corregir la vulnerabilidad ni las posibles obligaciones legales aplicables.

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5

El proyecto ReservaSalud utilizará métricas de calidad para evaluar el estado del servicio `citas-api`, comprobar el cumplimiento de los requisitos establecidos y realizar un seguimiento de su evolución.

La línea base inicial se obtiene del diagnóstico realizado en la Parte C. Las métricas se actualizarán durante el desarrollo del proyecto y permitirán comparar los resultados iniciales con los obtenidos en la versión v1.0.0.

### 12.1 Línea base de calidad (Lab 2)

Las siguientes métricas representan el estado inicial del proyecto (análisis de `main`, commit `c8cd90a`):

| Métrica | Línea base inicial | Herramienta / evidencia |
|---|---|---|
| Incidencias de seguridad | 7 incidencias | SonarQube Cloud, Parte C.1 (E4) |
| Vulnerabilidad de inyección SQL | 1 en el método `historial` de `servicio_citas.py`: High, CVSS 3.1 7,5 (clasificación del equipo); Blocker (SonarQube Cloud) | Parte C, SonarQube Cloud |
| Complejidad ciclomática | V(G) = 13 en `reservar`; `cancelar` 5, `crear_tablas` 3, `historial` 2 | Ruff, Parte C.2 |
| Change hotspots | servicio_citas.py: 10 modificaciones; main.py: 3; requirements.txt: 2; requirements.in: 2; docs/lab2-bitacora.md: 2; docs/evidencias/lab2/INDICE.md: 2 | Historial de Git, Parte C.3 (E5) |
| Bus factor | 2 autores en servicio_citas.py: Marta Ruiz, 8 commits (80 %); Óscar Lema, 2 commits (20 %). El 80 % de los cambios corresponde a la autora principal. | git shortlog -sn HEAD -- src/citas_api/servicio_citas.py, Parte C.3 (E5) |
| Deuda técnica | 36 min, ratio 0,3 %; mantenibilidad A | SonarQube Cloud, Parte C (E4) |
| Tamaño y duplicación | 431 líneas; 0,0 % de duplicación | SonarQube Cloud, Parte C (E4) |

### 12.2 Métricas de seguimiento

Para comprobar la evolución de la calidad se utilizarán las siguientes métricas:

| ID / Métrica | Objetivo o umbral | Método de medición |
|---|---|---|
| RC-1 · Vulnerabilidades | Cero vulnerabilidades altas o críticas abiertas fuera de los plazos establecidos en la sección 8 | Semgrep, Trivy y SonarQube Cloud |
| RC-2 · Contratos de arquitectura | Cero contratos de arquitectura incumplidos en `main` | `import-linter` |
| RC-3 · Disponibilidad | Disponibilidad mínima del 99,5 % durante una ventana de 30 días | Monitorización y panel del SLO «Reservar cita». Se medirá en el Lab 5 |
| RC-4 · Complejidad ciclomática | V(G) ≤ 10 en funciones nuevas o refactorizadas | Ruff, regla C901 |
| RC-5 · Capacidad de ser probado | Al menos una prueba de caracterización por cada operación crítica | `pytest -m caracterizacion` |
| RC-6 · Inyección SQL | Cero hallazgos de la regla personalizada de Semgrep por Pull Request | Regla personalizada de Semgrep, disponible desde la Parte I |

### 12.3 Informes y frecuencia de seguimiento

Los resultados de calidad se documentarán mediante las evidencias generadas por las herramientas de análisis y pruebas. Se utilizarán los siguientes mecanismos:

- **SonarQube Cloud:** seguimiento de incidencias, vulnerabilidades, deuda técnica y cumplimiento del Quality Gate.
- **Ruff e `import-linter`:** Ruff (regla C901, medición manual) e import-linter: comprobación de la complejidad ciclomática y de los contratos de arquitectura.
- **Semgrep y Trivy:** seguimiento de vulnerabilidades en el código y las dependencias.
- **pytest:** registro de los resultados de las pruebas automatizadas y de caracterización.
- **Git:** seguimiento de los archivos modificados, la participación de los autores y la concentración de conocimiento.

Los resultados relevantes se incorporarán a la documentación y a las evidencias del proyecto para facilitar su revisión y comparación.

### 12.4 Comparación de métricas: línea base y versión v1.0.0


| Métrica | Línea base (Lab 2) | v1.0.0 (cierre Lab 2) |
|---|---|---|
| Incidencias de seguridad | 7 | 0 |
| Inyección SQL en `historial` | 1 (High, CVSS 3.1 7,5) | 0 |
| Complejidad ciclomática de `reservar` | V(G) = 13 | `reservar` ya no está entre las funciones complejas; su lógica está en ReservarCita.__call__(3) y validar_solicitud (8). El máximo es V(G) = 8 |
| Change hotspots | `servicio_citas.py`: 10 modificaciones | servicio_citas.py: 12 modificaciones (incluye refactorización y borrado) |
| Bus factor | 2 autores en `servicio_citas.py`; el 80 % de los commits es de uno | 4 autores en src/citas_api: 62 % de Marta Ruiz y el resto de josquil, Óscar Lema e Irene Sáez. |
| Contratos de arquitectura incumplidos | No medido en la línea base | 0 (3 cumplidos) |
| Pruebas de caracterización | Pendientes de implementación | 30 pasan (de 42 pruebas totales, todas pasan) |


El objetivo de esta comparación será evaluar la evolución de la seguridad, la mantenibilidad, la fiabilidad y la capacidad de prueba de `citas-api` respecto a su estado inicial.


## 13. Riesgos  ·  Lab 2

A partir del diagnóstico realizado en la Parte C y del análisis del proyecto ReservaSalud, se identifican los siguientes riesgos de calidad. Para cada uno se indica su probabilidad, impacto y las medidas de mitigación previstas.

| ID | Riesgo identificado | Probabilidad | Impacto | Mitigación |
|---|---|---|---|---|
| R-1 | Vulnerabilidad de inyección SQL en el método `historial` de `servicio_citas.py`, que puede comprometer la confidencialidad de los datos sanitarios de los pacientes. | Alta | Alto | Corregir la vulnerabilidad en la Parte E, incorporar una prueba previa a la corrección y verificar la solución mediante los análisis de seguridad de Semgrep y SonarQube Cloud. |
| R-2 | Complejidad ciclomática elevada en la función `reservar`, con V(G) = 13, por encima del umbral establecido de 10. | Alta | Medio | Refactorizar la función en la Parte G y comprobar la complejidad mediante Ruff y la regla C901. |
| R-3 | Concentración del conocimiento en `servicio_citas.py`: Marta Ruiz concentra el 80 % de los commits analizados, mientras que Óscar Lema representa el 20 %. | Alta | Alto | Fomentar la revisión de código entre los miembros del equipo, documentar las funcionalidades y distribuir el conocimiento mediante las revisiones de Pull Requests. |
| R-4 | Presencia de 7 incidencias de seguridad identificadas en la línea base de SonarQube Cloud. | Alta | Alto | Revisar y clasificar las incidencias, priorizar su corrección según la severidad y respetar los plazos establecidos en la sección 8. |
| R-5 | Ausencia inicial de pruebas de caracterización para todas las operaciones críticas de `citas-api`. | Media | Alto | Incorporar pruebas automatizadas para reservar citas, cancelar citas y consultar el historial de pacientes mediante `pytest -m caracterizacion`, conforme al requisito RC-5. |

## 14. Mejora continua y revisión  ·  Lab 2

El Plan de Aseguramiento de la Calidad (PLAN-ACS) de ReservaSalud se revisará periódicamente para mantenerlo actualizado y adaptarlo a los cambios del proyecto, los resultados de las métricas de calidad y los nuevos riesgos identificados.

### 14.1 Frecuencia de revisión

El plan se revisará en los siguientes casos:

- Al finalizar cada laboratorio, para incorporar los resultados y las evidencias obtenidas.
- Cuando se produzcan cambios relevantes en la arquitectura, los requisitos de calidad o las herramientas de análisis.
- Cuando se identifiquen nuevas vulnerabilidades o riesgos que requieran modificar los criterios de calidad.

### 14.2 Responsables de revisión y aprobación

El responsable del proyecto, @josquil, coordinará las revisiones y aprobará las modificaciones del PLAN-ACS. El desarrollador y el revisor asignado, @prin22, participarán en la revisión de los cambios para comprobar que las modificaciones mantienen la coherencia con los requisitos de calidad y los Quality Gates establecidos.

Los cambios del plan se realizan mediante Pull Request y, conforme a G3, deben ser aprobados por una persona distinta de su autor.

### 14.3 Registro de cambios

El historial de modificaciones del plan quedará registrado en dos lugares:

- **Tabla de versiones del PLAN-ACS:** recogerá la versión, la fecha y una descripción de los cambios realizados.
- **Pull Requests de GitHub:** conservarán las modificaciones propuestas, las revisiones, los comentarios y las aprobaciones correspondientes.

De esta forma, se garantiza la trazabilidad de las decisiones y la evolución del plan de calidad durante el desarrollo de ReservaSalud.
