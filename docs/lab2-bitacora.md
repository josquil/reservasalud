# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

### Parte 0
Python 3.12.3
Docker version 29.8.0, build 88096ef
Docker Compose version v5.5.1
GNU Make 4.3
CONTAINER ID   IMAGE                                                COMMAND                  CREATED       STATUS                    PORTS                                         NAMES
b128daa5f47e   container-registry.oracle.com/database/free:latest   "/bin/bash -c $SCRIP…"   7 weeks ago   Up 55 minutes (healthy)   0.0.0.0:1521->1521/tcp, [::]:1521->1521/tcp   oralab-26ai

¿Qué versión de Compose tienes y por qué la guía pide la 2.x o posterior?
Tengo la versión 5.5.1. Se piden versiones posteriores a la 2.x porque permiten usar la condición service_healthy dentro de depends_on, de modo que la API espera a que PostgreSQL esté preparado antes de iniciarse.

### Parte A
¿Qué diferencia hay, en la nota, entre copiar una función de una IA y declararlo bien, y dejar que un agente haga vuestros commits? ¿Por qué creéis que la política distingue así los dos casos?
Copiar código de una IA, ejecutarlo, entenderlo y declarar correctamente cómo se ha utilizado daría una nota de 8 sobre 10, partiendo de una nota de 8,0. Dejar que una IA haga los commits, entendiendo el trabajo realizado, daría un 5,85 sobre 10, partiendo de una nota de 9,0, debido a la penalización D2, que descuenta un 35 % o 3 puntos (la que resulte mayor). Si además no se entiende el trabajo, la nota bajaría a 2,34 sobre 10 por el control de autoría. Hacer commits es que los alumnos decidan que los cambios realizados son correctos.


### B.3 Reglas de negocio de reservar y cancelar

Probadas con curl contra la API local (puerto 18000).
La evidencia docs/evidencias/lab2/E3_20261226T205927Z.txt demuestra la reserva, el historial y el SMS.

**reservar (POST /citas)**
- Fin de semana → 422, "La consulta no abre en fin de semana"
- Hora fuera del horario (07:45) → 422, "Fuera del horario de consulta"
- Especialidad desconocida (traumatologia) → 422, "Especialidad desconocida"

**cancelar (DELETE /citas/{cita_id})**
- Cita con antelación suficiente → 204, sin cuerpo. SMS de Mailpit: "ReservaSalud: se ha cancelado su cita de dermatologia del 05/01/2027 a las 10:00. Ref. 3"
- Cita ya cancelada → 409, "La cita ya estaba cancelada"
- Cita inexistente (id 9999) → 404, "La cita no existe"
- Cita a menos de 24 h → 409, "Solo se puede cancelar con 24 horas de antelación"
- id que no es un número → 422, error de validación de FastAPI: "{"detail":[{"type":"int_parsing","loc":["path","cita_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"ID2"}]}"

**Observaciones (mis palabras):**
- La prueba de las 24 horas depende de la hora a la que se ejecuta, porque la cita del 29/12 a las 10:00 solo estaba a menos de 24 h por haberla reservado el 28/12 a las 11:00. Es no determinista.
- Las citas Ref. 1 y Ref. 2 tienen distinto destinatario según cómo se escribió el número de teléfono: una con prefijo (34600111222@sms.reservasalud.test) y otra sin él (600111444@sms.reservasalud.test). Prueba: docs/evidencias/lab2/E3_20261226T205927Z.txt

### B.4 Mapa de componentes
¿Cuántas flechas rojas os han salido? ¿Qué significa eso para probar `reservar` sin arrancar Docker?
Han salido 3: create_engine -> PostgreSQL, smtplib.SMTP -> Mailpit y la última de datetime.now -> reloj del sistema. Esto significa que sin las dependencias externas: PostgreSQL, Mailpit y reloj del sistema (ya que el resultado depende de la hora de ejecución), no se podría reservar sin arrancar Docker. import os posiblemente se esté usando para variables de entorno, por lo que no requiere usar Docker ni de otro servicio.

### C.1 Primer análisis en SonarQube Cloud
| Medida | Valor | Qué os dice |
|---|---|---|
| Lines of Code | 431 | Líneas totales de código analizado. |
| Technical Debt | 36 min | Se necesitarían unos 36 minutos para corregir los problemas detectados (tiempo estimado). |
| Technical Debt Ratio | 0,3 % | Porcentaje de código que necesita mejoras obtenido de: coste de corregir la deuda / coste de escribir el código |
| Maintainability rating | A | El código tiene poca deuda técnica y buena mantenibilidad. |
| Security issues | 7 | Posibles vulnerabilidades a revisar. |
| Security hotspots | 0 | No hay fragmentos que representen posibles riesgos de seguridad. |
| Duplications | 0,0 % | No hay bloques de código repetidos. |

Evidencia: docs/evidencias/lab2/E4_20261228T193927Z.txt

### C.2 Ruff y la complejidad ciclomática

1. Pregunta. ¿Cuántos caminos independientes tiene `cancelar` y cuántas pruebas necesita como mínimo para cubrirlos? Tiene 5 caminos independientes y necesita al menos 5 pruebas.
2. Datos. El código de `cancelar` en `servicio_citas.py`: 4 decisiones (`if`).
3. Fórmula. V(G) = P + 1, donde P es el número de predicados (cada `if`, `elif`, `for`, `while` y cada `except`). Ruff no suma los `and` y `or` dentro de una condición.
4. Sustitución. V(G) = 4 + 1 = 5.
5. Comprobación de sentido. Ruff informa de V(G) = 5 para `cancelar` (`cancelar (5 > 1)`), igual que mi cálculo.
6. Interpretación y decisión. Como mínimo se necesitan 5 pruebas. Para no depender de la hora real, serían dos pruebas a modificar, se puede controlar o simular datetime.now().

Salida de Ruff:
(.venv) administrator@elitehp:~/reservasalud$ ruff check src
ruff check src --select C901 --config 'lint.mccabe.max-complexity=1' --output-format concise
B904 Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
  --> src/citas_api/servicio_citas.py:79:13
   |
77 |             inicio = datetime.fromisoformat(datos.get("inicio", ""))
78 |         except ValueError:
79 |             raise HTTPException(status_code=422, detail="Fecha no válida")
   |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
80 |         if inicio < datetime.now():
81 |             raise HTTPException(status_code=422, detail="No se puede reservar en el pasado")
   |

Found 1 error.
src/citas_api/servicio_citas.py:40:9: C901 `crear_tablas` is too complex (3 > 1)
src/citas_api/servicio_citas.py:67:9: C901 `reservar` is too complex (13 > 1)
src/citas_api/servicio_citas.py:143:9: C901 `cancelar` is too complex (5 > 1)
src/citas_api/servicio_citas.py:176:9: C901 `historial` is too complex (2 > 1)
Found 4 errors.

Valor de Ruff para `reservar`: 13.

¿Significa que el código es bueno que `ruff check src` encuentre un único problema (B904)? No tiene por qué, ya que Ruff depende de las reglas que tenga activadas, con las que tiene actualmente solo encontró que al lanzar una excepción dentro de un bloque except, sería mejor usar raise...from err, por ejemplo.

Umbral de V(G) que propongo para el código nuevo: propongo un máximo de 10 de complejidad ciclomática para las funciones nuevas. reservar supera el límite y es mejor dividirla en funciones más pequeñas. Las demás funciones están por debajo del umbral.

### C.3 Hotspots y bus factor en el historial

| Archivo | Cambios (commits) | Suma de V(G) de sus funciones | Cambios x V(G) |
|---|---|---|---|
| src/citas_api/servicio_citas.py | 10 | 1 + 13 + 5 + 2 + 3= 24 | 10 x 24 = 240 |
| src/citas_api/main.py | 3 | 1 + 1 + 1 + 1 + 1 = 5| 3 x 5 = 15  |

¿Qué archivo es el hotspot y por cuánto? ¿Qué porcentaje de sus cambios hizo una sola persona y
qué riesgo supone (bus factor, Tema 2, §2.2, págs. 38 y 39)? ¿Cuántos de los 15 mensajes de commit
siguen Conventional Commits?
El archivo con mayor hotspot es servicio_citas.py con 240 puntos superando por 225 puntos a main.py, esto hará que se concentren más cambios y complejidad y necesitará más atención en revisiones y pruebas.
Marta realizó el 80% de los cambios (8 commits) frente a los 2 commits de Óscar, y esto puede provocar un riesgo de bus factor, ya que si Marta no está, será complicado mantenerlo o modificarlo.
De los 15 commits, 7 tienen un formato Conventional Commits (representando un 46,7%) y los otros 8 no usan prefijos ( feat:, docs:,...).

### C.4  El ratio de deuda técnica
1. Pregunta. ¿Qué proporción del coste de escribir citas-api habría que invertir para eliminar su deuda técnica, y qué calificación le corresponde? Habría que invertir un 0,3% aprox. del coste de desarrollo. Su calificación sería A.
2. Datos. L = líneas de código (Lines of Code, Paso C.1), en líneas. D = deuda técnica (Paso C.1), en minutos (recordad: 1 d = 8 h). c = 30 min/línea, coste de desarrollo por línea que usa SonarQube por defecto. L = 431 líneas, D = 36 minutos de deuda técnica y c = 30 minutos por línea de código.
3. Fórmula. Ratio = D / (c × L). El denominador estima el coste de escribir el código desde cero; por eso el ratio no tiene unidades: minutos entre minutos. El resultado es la proporción de desarrollar el código que supondría eliminar la deuda técnica.
4. Sustitución. Ratio = 36 min / (30 min/línea × 431 líneas) = (36 / 12930) x 100 = 0,28%.
5. Comprobación de sentido. Si D = 0, el ratio es 0 % (sin deuda). Si D igualara el coste de escribir todo el código el ratio sería 100% y sería mejor rehacer el proyecto. Mi resultado, redondeado, coincide con el 0,3% de SonarQube.
6. Interpretación y decisión. La calificación es A, ya que el ratio está por debajo del 5%, pero reservar tiene una complejidad de 13 y el 80% de los commits de servicio_citas.py los ha hecho una sola persona, por lo que una deuda técnica baja no refleja las dificultades de complejidad y dependencia del código.

### C.5  Una vulnerabilidad que ninguna medida anterior ha señalado con claridad
¿Qué severidad le habéis asignado y por qué? Según el plan de ReservaSalud (Tema 3, §3.8.4, pág. 155:
crítica 48 h · alta 7 días), ¿de cuánto tiempo disponéis para corregirla? ¿La detectó SonarQube en C.1, y
cómo la clasificó?
Severidad High porque se trata de una inyección SQL, la vulnerabilidad afecta a la información sanitaria especialmente protegida (según el RGPD) y por comprometer la confidencialidad de los historiales médicos de los pacientes. La calculadora CVSS 3.1 la puntuó con un 7,5. Su explotación requiere acceso a la API sin interacción de otra persona y manipulando el parámetro de teléfono en la petición. Se dispone de un plazo máximo de 7 días. SonarQube también lo detectó en C.1 y lo clasificó como un problema de gravedad Blocker.

## Sesión 2 (Partes D y F)

### D.1 De ISO/IEC 25010 a requisitos medibles

| ID | Característica · subcaracterística | Requisito medible | Cómo se mide (evidencia) |
|---|---|---|---|
| RC-3 | Fiabilidad · Disponibilidad | El servicio citas-api deberá mantener una disponibilidad mínima del 99,5 % durante una ventana de 30 días. Se considerarán disponibles las peticiones que no devuelvan errores HTTP 5xx. | Monitorización del servicio y panel de disponibilidad mediante el SLO de «Reservar cita». Se medirá en el Lab 5. El umbral del 99,5 % se justifica en D.2 tomando como referencia el borrador de SLO del Tema 3, §3.8.4, pág. 154. |
| RC-4 | Mantenibilidad · Analizabilidad | Las funciones nuevas deberán tener una complejidad ciclomática V(G) ≤ 10. Este umbral también se aplicará a las funciones existentes cuando se refactoricen. | Regla C901 de Ruff, configurada con un umbral de complejidad 10 y ejecutada en G0 y G1. Actualmente C901 no está activa en la configuración del proyecto. La función reservar, con V(G) = 13, incumple el umbral y deberá abordarse en la refactorización de la Parte G. |
| RC-5 | Mantenibilidad · Capacidad de ser probado (Testability) | Cada operación crítica de citas-api deberá disponer de al menos una prueba automatizada de caracterización. Las operaciones críticas son reservar cita, cancelar cita y consultar el historial de pacientes. | Ejecución de pytest -m caracterizacion y comprobación de que cada una de las tres operaciones dispone de al menos una prueba. |
| RC-6 | Seguridad · Confidencialidad | Cada Pull Request deberá presentar cero hallazgos de la regla personalizada de Semgrep que detecta llamadas a text() con argumentos no literales. | Análisis SAST mediante una regla personalizada de Semgrep en cada PR. Resultado esperado: 0 hallazgos. Control disponible a partir de la Parte I. |


## 1. Resultado de las pruebas de caracterización

Se han ejecutado las pruebas mediante:

```bash
pytest -m caracterizacion -v
```

- Pruebas ejecutadas: 29.
- Pruebas superadas: 29.
- Pruebas fallidas: 0.

Las pruebas documentan el comportamiento actual de `citas-api` antes de la refactorización de la Parte G. Su objetivo es detectar cambios de comportamiento, no comprobar que el comportamiento actual sea necesariamente correcto.

## 2. Resumen de los 29 casos

| Área | Casos | Comportamiento comprobado |
|---|---|---|
| Ejemplo de la guía | 1 | Reserva de dermatología: primer profesional y SMS. |
| Reserva | 11 | Duración, asignación de profesionales, conflictos 409, normalización del teléfono, SMS y validaciones 422. |
| Solapamiento de citas | 1 | Cardiología a las 10:00 y 10:15 con la misma profesional. |
| Horario | 9 | Límites horarios, intervalos de 15 minutos, fines de semana y aceptación de citas que terminan después del cierre. |
| Cancelación e historial | 7 | Cancelación, SMS, conflictos, citas inexistentes, liberación de huecos, historial y especialidades. |
| **Total** | **29** | Todas superadas. |

## 3. Clases de equivalencia y valores límite

### Clases de equivalencia

| Clase | ¿Válida? | Representante | Resultado observado |
|---|---|---|---|
| Antes de la apertura | No | 07:45 | Se rechaza. |
| Dentro del horario, múltiplo de 15 | Sí | 08:15 | Se acepta. |
| Después del último inicio | No | 19:45 | Se rechaza. |
| Minuto no múltiplo de 15 | No | 10:07 | Se rechaza. |
| Fin de semana | No | Un sábado | Se rechaza. |

### Valores límite

| Límite | Justo debajo | En el límite | Justo encima |
|---|---|---|---|
| Apertura | 07:45 (rechazado) | 08:00 | 08:15 |
| Último inicio | 19:15 | 19:30 | 19:45 (rechazado) |

Hallazgo: el sistema acepta una reserva de Cardiología a las 19:30, aunque la cita termina a las 20:15, después del horario de cierre.

## 4. Hallazgos de comportamiento inesperado

Se documentan dos comportamientos como parte del estado actual del sistema, sin corregirlos en esta fase:

- **Solapamiento en Cardiología:** al reservar una cita a las 10:00 y otra a las 10:15, ambas se asignan a la misma profesional aunque sus duraciones se solapan. El sistema solo detecta conflictos cuando coinciden exactamente las horas de inicio. Prueba: `test_cardiologia_1000_y_1015_se_solapan_con_la_misma_profesional`. Issue asociado: #12.
- **Reserva fuera del horario de cierre:** el sistema acepta una cita de Cardiología a las 19:30, de 45 minutos, que termina a las 20:15. Prueba: `test_cardiologia_a_las_1930_se_acepta_y_termina_despues_del_cierre`.

Estos hallazgos deberán tenerse en cuenta durante la refactorización de la Parte G.

## 5. Regla de cancelación de las 24 horas

No se ha incorporado una prueba para comprobar la regla de cancelación con 24 horas de antelación.

El comportamiento depende de la fecha y hora reales de ejecución, por lo que la misma prueba podría dar resultados distintos según el momento en que se ejecute. Por ejemplo, una cita prevista para mañana puede caer en sábado o ya fuera del horario de atención.

En la Parte G se introducirá un reloj inyectable (`RelojFijo`) que permita controlar la fecha y hora durante las pruebas y comprobar esta regla de forma determinista.

## 6. Vulnerabilidad de inyección SQL

En el diagnóstico de la Parte C se identificó una inyección SQL en el método `historial` de `servicio_citas.py`. Se ha confirmado reproduciéndola contra la API local: la consulta `x' OR '1'='1` devuelve las citas de todos los pacientes.

- Severidad asignada por el equipo: High.
- Puntuación: CVSS 3.1: 7,5.
- Clasificación de SonarQube Cloud: Blocker.
- Riesgo: exposición de datos de salud y pérdida de confidencialidad de los historiales de pacientes.
- Plazo de corrección: 7 días, según la sección 8 del PLAN-ACS para severidad alta.

Estado: pendiente de corrección. Se corregirá en esta Parte E, primero con una prueba que falla (evidencia E7a) y después con la consulta parametrizada y la prueba en verde (evidencia E7b).

### F.4  Revisar el trabajo de vuestro compañero

**suggestion (non-blocking):** <qué cambiarías> because <motivo>. <propuesta concreta>.
**question:** <duda real que no sabes responder mirando el diff>?
**issue:** <problema que bloquea>. <por qué> y <cómo arreglarlo>.
**praise:** <qué está bien y por qué>.

## Sesión 3 (Partes G y H)

### G.8 - Medir tiempo y determinismo de la suite
1. Pregunta. Cuando citas-api tenga 400 pruebas, ¿cuánto tardará la suite si todas fueran como las de caracterización y cuánto si el 90% fueran unitarias?

2. Datos.

| Dato  | Tu valor |
|---|---|
| Tiempo medio por prueba de caracterización  | 192,2 ms |
| Tiempo medio por prueba unitaria | 7,5 ms |
| Pruebas de la suite hipotética | 400 |
| Fracción unitaria de la pirámide | 0,9 |

3. Fórmulas

Ttodas = N × tc. Tpirámide = f × N × tu + (1 − f) × N × tc.

4. Sustitución.
Ttodas = 400 × 192,2 =76.880 ms = 76,88 s.
Tpirámide = 0,9 × 400 × 7,5 ms + 0,1 × 400 × 192,2 ms =2.700 ms + 7.688 ms = 10.388 ms ≈ 10,39 s.
Cociente = 76,88 / 10,39 ≈ 7,4

5. Comprobación de sentido.

Si f =0, las dos fórmulas dan lo mismo: 76,88 s.

Si f=1, la suite tarda N x tu =400×7,5 ms =3 s.

El cociente 7,4 está entre 1 y tc / tu = 192,2/7,5≈25,6. Es coherente.

6. Interpretación y decisión. Por tanto, la pirámide es unas 7,4 veces más rápida: 10,39 s frente a 76,88 s. Con 30 ejecuciones diarias se ahorran (76,88 − 10,39) × 30 ≈ 1.995 s, unos 33 minutos por persona y día.

Mantener la pirámide de pruebas tradicional, apostando por una base sólida y amplia de pruebas unitarias y un volumen reducido de pruebas de integración. Esto garantiza un feedback rápido en el desarrollo y un mantenimiento sostenible a largo plazo.


7. ¿Cumple vuestra suite unitaria el requisito de capacidad para ser probado? Sí. Las 12 pruebas unitarias ejercitan reservar, cancelar y consultar el historial con RepositorioEnMemoria, NotificadorEspia y RelojFijo, sin base de datos ni SMTP, y pasan con Docker parado (E10b).

¿Es determinista ahora la prueba de las 24 horas? Sí. La prueba de las 24 horas es completamente determinista porque hace uso de RelojFijo, lo que evita la dependencia de el reloj real. Para reforzarlo, se comprueban los valores límite: 24 h 1 min se permite, 24 h exactas se permite y 23 h 59 min se rechaza.

Ahorro diario:
El cálculo se plantea suponiendo 30 ejecuciones diarias, lo cual corresponde al supuesto del ejemplo de la guía y no a una medición propia.

### H.2 - Prueba de fuego: romperla a propósito
¿Por qué se rompe también el contrato de los casos de uso si no habéis tocado `aplicacion/`?
Añadí a dominio/modelos.py dos imports prohibidos, smtplib y sqlalchemy. El contrato de los casos de uso es de tipo forbidden y prohíbe esos módulos de forma directa o indirecta. aplicacion/citas.py importa dominio.modelos (línea 5), y dominio.modelos importa smtplib (línea 3) y sqlalchemy (línea 4). lint-imports mostró esa cadena completa en la E11a, que terminó con código de salida 1 y dos contratos rotos: el del dominio y el de los casos de uso.
¿Qué os dice eso sobre las dependencias transitivas?
El contrato se rompe porque aplicacion llega a smtplib y sqlalchemy a través de dominio.modelos, aunque su código no cambie. Una dependencia prohibida puede colarse en una capa por un módulo del que depende, y una revisión manual de aplicacion/ no la vería. Por eso los contratos se evalúan sobre el grafo completo de imports y no solo sobre las líneas de cada archivo. Además, la cadena indica dónde está el problema: se corrige en dominio.modelos, no en los casos de uso.

## Sesión 4 (Partes I y J)

### I - CodeOwners y regla definitiva de main
Las reglas se han endurecido después de subir el archivo CODEOWNERS.
