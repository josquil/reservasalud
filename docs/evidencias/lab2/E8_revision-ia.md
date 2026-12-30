Herramienta: Perplexity | Fecha: 2026-12-29 | Dónde: chat 

**Veredicto: Request changes.** El archivo tiene varios bloqueantes: dobles reservas por solapamiento y por concurrencia, endpoints sin autorización sobre datos de salud, y un fallo de SMTP que deja la reserva hecha pero devuelve error. Las líneas son aproximadas, porque las conté a mano sobre el archivo tal como se muestra. Los problemas están agrupados en las cuatro áreas que pediste (corrección y seguridad, SOLID, pruebas y estilo). 

## Corrección y seguridad

| # | Línea | Principio o regla | Gravedad | Propuesta |
|---|---|---|---|---|
| 1 | ~100-107 | Corrección: la comprobación de disponibilidad usa `inicio = :i`, no solapamiento. Una cita de cardiología (45 min) a las 10:00 y otra a las 10:15 con el mismo profesional se aceptan. | Alta | Comprobar `inicio < :fin AND fin > :i`. Mejor aún, añadir en BD una restricción `EXCLUDE USING gist (profesional_id WITH =, tsrange(inicio, fin) WITH &&) WHERE (estado='activa')`. |
| 2 | ~94-119 | Concurrencia (TOCTOU): se hace SELECT y luego INSERT sin bloqueo. Dos peticiones simultáneas reservan el mismo hueco. | Alta | Usar la restricción de exclusión del punto 1 y capturar `IntegrityError` para devolver 409. Como alternativa, `SELECT … FOR UPDATE` sobre los profesionales. |
| 3 | ~143-161 | Seguridad (OWASP A01, control de acceso roto / IDOR): `cancelar(cita_id)` no comprueba quién llama. Los IDs son secuenciales, así que cualquiera cancela citas ajenas. | Alta | Exigir autenticación y verificar que la cita pertenece al usuario. Si no hay cuentas, pedir un token de cita aleatorio (UUID) o teléfono más código OTP. |
| 4 | ~176-199 | Seguridad y privacidad (RGPD, art. 9, datos de salud): `historial(telefono)` devuelve especialidad, profesional y fechas a quien conozca el número. | Alta | Autenticar y autorizar. Limitar la información devuelta y registrar los accesos. |
| 5 | ~31-34 | Seguridad (A05/A07, secretos): hay credenciales de BD por defecto en el código, y si falta `DATABASE_URL` se conecta con ellas sin avisar. | Alta | Exigir la variable (`os.environ["DATABASE_URL"]`) y fallar al arrancar. Cargarla desde un gestor de secretos o desde `pydantic-settings`. |
| 6 | ~121-133 | Fiabilidad: el correo se envía después del commit y sin `try/except`. Si SMTP falla, el cliente recibe 500 pero la cita existe. Al reintentar crea un duplicado. Además bloquea la petición hasta 10 s. | Alta | Desacoplar el envío con `BackgroundTasks` o una cola (patrón outbox). Capturar y registrar errores de notificación sin deshacer la reserva. Añadir idempotencia con una clave de petición. |
| 7 | ~86-91 | Regla de negocio: solo se valida que el inicio sea ≤19:30. Una cita de cardiología a las 19:30 termina a las 20:15, fuera de horario. | Media | Comprobar `fin.time() <= CIERRE`. Calcular `fin` antes de validar. |
| 8 | ~77-81, ~153-155 | Zonas horarias: `datetime.now()` es naíf y depende del servidor. `fromisoformat` puede devolver un datetime con zona y la comparación lanza `TypeError`, que acaba en 500. El cambio de hora (DST) también afecta. | Media | Usar `zoneinfo.ZoneInfo("Europe/Madrid")`. Rechazar o normalizar fechas con zona. Guardar `TIMESTAMPTZ`. |
| 9 | ~68-79 | Validación de entrada: `datos` es un dict sin tipar. Un teléfono que no sea str provoca `AttributeError`, e `inicio: null` provoca `TypeError`. No hay longitud máxima. | Media | Usar un modelo Pydantic (`ReservaIn`) con `Enum` de especialidad, `constr` y validadores. FastAPI devolverá 422 de forma automática. |
| 10 | ~73 y ~177 | Consistencia de datos: `reservar` conserva el `+` al guardar, pero `historial` solo quita espacios. `+34600…` y `34600…` no coinciden. | Media | Normalizar en una única función, por ejemplo a formato E.164 con `phonenumbers`. |
| 11 | ~121-129 | Privacidad: el SMS incluye la especialidad (dato de salud) y viaja por una pasarela de correo sin TLS ni autenticación. | Media | Minimizar el texto («su cita del dd/mm a las HH:MM») y usar `starttls()` y `login()`. |
| 12 | ~143-161 | Concurrencia: `cancelar` lee y luego actualiza sin bloqueo. Dos cancelaciones simultáneas envían dos SMS. | Baja | Usar `UPDATE … WHERE id=:id AND estado='activa' RETURNING …` y comprobar `rowcount`. |
| 13 | ~131-133 | Robustez: el cliente SMTP no se cierra si `send_message` falla. | Baja | Usar `with smtplib.SMTP(...) as s:`. |

## Diseño y SOLID

| # | Línea | Principio | Gravedad | Propuesta |
|---|---|---|---|---|
| 14 | 29-199 (clase) | SRP: una clase valida, aplica reglas, hace SQL, envía correos y lanza excepciones HTTP. | Alta | Separar `ReservaValidator` (o modelo Pydantic), `CitaRepository`, `Notificador` y `ServicioCitas` (orquestación). |
| 15 | 12 y todos los `raise HTTPException` | Capas y DIP: el dominio depende de FastAPI. | Media | Lanzar excepciones de dominio (`HorarioInvalido`, `SinDisponibilidad`) y traducirlas a HTTP en el router con `exception_handler`. |
| 16 | ~30-38 | DIP e inyección de dependencias: el constructor crea el engine y lee el entorno, así que no se puede testear sin Postgres real. | Alta | `__init__(self, repo: CitaRepository, notificador: Notificador, reloj: Callable[[], datetime])`. Construir todo en un módulo de composición. |
| 17 | ~40-65 | SRP y operaciones: DDL y seed se ejecutan en cada instancia. Varios workers pueden competir y duplicar los profesionales. `PROFESIONALES` es dato, no código. | Media | Usar migraciones con Alembic. Cargar el seed en un script aparte. Añadir `UNIQUE(nombre)`. |
| 18 | ~15 y ~88-91 | DRY y OCP: la duración está definida en `DURACIONES` y repetida en el `if` de cardiología. Si añades una especialidad, hay que tocar varios sitios. | Media | `fin = inicio + timedelta(minutes=DURACIONES[esp])`. Mejor, una tabla `especialidades` o un dataclass de configuración. |
| 19 | ~122-133 y ~163-174 | DRY: el bloque de correo está duplicado. | Media | Un método `Notificador.enviar_sms(telefono, texto)` con plantillas. |
| 20 | ~187-191 | Rendimiento: consulta N+1, una query por cita para obtener el nombre del profesional. | Media | Hacer `JOIN profesionales`, y añadir paginación y un índice `(telefono, inicio)`. |
| 21 | ~55 | Normalización: `especialidad` está duplicada en `citas` y en `profesionales`. | Baja | Derivarla por JOIN o guardar `especialidad_id` con FK. |
| 22 | ~99-109 | Equidad: se asigna siempre al primer profesional libre por `id`, así que los últimos casi nunca reciben citas. | Baja | Elegir al de menor carga o rotar, y documentar la decisión. |

## Pruebas

Con el diseño actual no hay tests posibles sin Postgres y SMTP reales, y eso explica el «nadie se atreve a tocarlo» del docstring (líneas 3-4). Propongo estos cambios:

- **Alta:** antes de refactorizar, añadir tests de caracterización con `pytest`, una BD efímera (`testcontainers` o Postgres en CI) y `aiosmtpd` o un `Notificador` falso.
- **Alta:** tests de regresión para los bugs 1, 2, 6 y 7. Cubren solape 10:00/10:15 en cardiología, 20 hilos reservando el mismo hueco (debe haber exactamente 1 éxito y el resto 409), fallo de SMTP con la cita persistida y cardiología a las 19:30.
- **Media:** tests parametrizados de validación: sábado y domingo, 07:59 y 19:45, minutos que no sean múltiplo de 15, teléfono corto, fecha con zona, `inicio=None`.
- **Media:** tests de cancelación. Cubren justo 24 h antes y 23:59 h antes, cita ya cancelada, cita pasada, ID inexistente y acceso por un tercero (debe dar 403 tras corregir el punto 3).
- **Media:** inyectar el reloj (`reloj()`) para que los tests no dependan de `datetime.now()`.
- **Baja:** cobertura mínima en CI (por ejemplo `--cov-fail-under=80`), además de `ruff`, `mypy` y `bandit`.

## Estilo

| # | Línea | Regla | Gravedad | Propuesta |
|---|---|---|---|---|
| 23 | todo el archivo | PEP 484/257: faltan anotaciones de tipo y docstrings. `datos` es un dict opaco. | Media | Añadir type hints, `TypedDict` o Pydantic, y docstrings con las reglas de negocio. |
| 24 | ~75, ~79 | Ruff B904: `raise` dentro de `except` sin `from`. | Baja | `raise HTTPException(...) from exc`, o `from None` si no debe encadenarse. |
| 25 | ~127-129, ~168-170 | Legibilidad: se concatenan cadenas con `+`. | Baja | Usar f-strings o plantillas. |
| 26 | ~74, 84, 86 | Números mágicos (9 dígitos, 15 min, 8:00, 19:30, 24 h). | Baja | Constantes con nombre (`APERTURA`, `CIERRE`, `PASO_MINUTOS`, `ANTELACION_CANCELACION`). |
| 27 | ~131, ~172 | Nombres poco descriptivos (`s`, `n`, `p`, `esp`, `tel`). | Baja | Usar `smtp`, `total`, `profesional` y otros nombres completos. |
| 28 | todo el archivo | No hay logging ni trazabilidad. Un 409 o un fallo de SMTP no deja rastro. | Media | Usar `logging` estructurado, sin datos personales en claro (enmascarar el teléfono). |
| 29 | mezcla | Se mezclan idiomas: nombres en español con términos técnicos en inglés. | Baja | Fijar una convención y documentarla. |

## Orden sugerido

1. **Bloqueantes de este PR:** puntos 1, 2, 3, 4, 5 y 6.
2. **Siguiente PR:** inyección de dependencias y separación en capas (14-16, 19), junto con los tests de caracterización.
3. **Después:** el resto (zonas horarias, N+1, estilo y migraciones).