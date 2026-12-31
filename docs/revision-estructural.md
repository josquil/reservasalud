# Revisión estructural de `servicio_citas.py`

## 1. Revisión SOLID y code smells

| Smell o principio | Dónde (línea) | Severidad | Comentario con Conventional Comments |
|--|--|--|--|
| SRP | 29 - 176 | Alta | issue (blocking): ServicioCitas concentra demasiadas responsabilidades: validación, disponibilidad, envío de SMS y gestión de errores HTTP. Esto dificulta su mantenimiento y evolución. Se propone separar dominio, casos de uso y adaptadores, siguiendo la decisión del ADR-0001. |
| DIP | 35, 80, 131, 153 - 155, 172 | Media | issue (non-blocking): El motor de base de datos, el servidor SMTP y el reloj se crean directamente dentro de la clase. Esto genera dependencias concretas y dificulta las pruebas aisladas. Se propone inyectar estas dependencias mediante el constructor. |
| OCP / dos fuentes de verdad | 15 y 88 - 91 | Media | issue (non-blocking): La duración de las especialidades aparece en DURACIONES y también en condiciones específicas para Cardiología. Esto obliga a modificar varios lugares al incorporar una especialidad y puede provocar inconsistencias. Se propone utilizar únicamente DURACIONES[esp]. |
| DRY | 122 - 131 frente a 163 - 172 | Media | suggestion (non-blocking): La construcción de EmailMessage y el envío SMTP se repiten en los métodos de reserva y cancelación. Se propone extraer esta funcionalidad a un componente notificador reutilizable. |
| Capa equivocada | 70 - 87, 111, 150 - 156 | Alta | issue (blocking): La lógica de negocio utiliza HTTPException, por lo que queda acoplada a la capa HTTP. Se propone utilizar excepciones de dominio y traducirlas a respuestas HTTP desde main.py. |
| Números mágicos | 86 y 155 | Baja | nitpick (non-blocking): Los valores time(8, 0), time(19, 30) y hours=24 representan reglas de negocio, pero aparecen directamente en el código. Se propone extraerlos a constantes con nombres descriptivos para facilitar su comprensión y mantenimiento. |
| Defecto lógico | 100 - 108 | Alta | issue (blocking): La comprobación de disponibilidad solo detecta coincidencias exactas en la hora de inicio, permitiendo reservas que se solapan para una misma profesional. Está relacionado con el Issue #12. Se propone comprobar la intersección entre los intervalos de las citas. La corrección se realizará en un PR independiente. |

## 2. Auditoría de la revisión de la IA

| Comentario de la IA (resumido) | Clasificación | Prueba que lo demuestra |
|---|---|---|
| #1 La disponibilidad solo compara la hora de inicio y no detecta reservas solapadas. | Correcto | Líneas 100-108 e issue #12. Las pruebas de caracterización fijan que cardiología a las 10:00 y a las 10:15 se asigna a la misma profesional. |
| #2 Dos peticiones simultáneas pueden reservar el mismo hueco porque no hay bloqueo. | Correcto | Se hace una consulta de disponibilidad y luego un INSERT sin protección frente a concurrencia (líneas 99-117). |
| #3 La cancelación no comprueba la identidad de quien la solicita. | Correcto | `cancelar(cita_id)` (línea 143) no verifica que la cita pertenezca a quien llama. |
| #5 Hay credenciales de BD por defecto en el código. | Correcto | Líneas 30-33: URL con usuario y contraseña por defecto si falta `DATABASE_URL`. |
| #6 Un fallo de SMTP deja la reserva registrada pero la API devuelve error. | Correcto | El envío se hace después de guardar la cita (líneas 121-134) y no hay `try/except`. |
| #7 Se permite reservar a las 19:30 aunque la cita termine después del cierre. | Correcto | Línea 86 del servicio y la prueba `test_horario.py:41` (`test_cardiologia_a_las_1930_se_acepta_y_termina_despues_del_cierre`). |
| #8 Comparar fechas con y sin zona horaria da error. | Correcto | `python3 /tmp/prueba_fechas.py`: `TypeError can't compare offset-naive and offset-aware datetimes`. |
| #9 La validación no controla valores nulos. | Correcto | Misma ejecución: `TypeError fromisoformat: argument must be str`; solo se captura `ValueError` (línea 78). |
| #24 `raise` sin `from` en dos sitios (~75 y ~79). | Correcto en parte | `ruff check src --select B904` da un solo hallazgo, en la línea 79. |
| #11 El SMS incluye datos de salud y viaja por correo sin TLS ni autenticación. | Correcto en parte | Líneas 122-131: el mensaje lleva la especialidad y se envía con `smtplib.SMTP` sin `starttls()` ni `login()`. La gravedad es discutible, porque en el laboratorio la pasarela es Mailpit local. |
| #17 DDL y seed se ejecutan en cada instancia. | Discutible | `__init__` llama a `self.crear_tablas()` (línea 38). Es mala práctica frente a migraciones, pero en un servicio con una sola instancia funciona. |
| #22 Repartir las citas entre profesionales. | Discutible | Cambiaría el comportamiento heredado (primer profesional libre por id) que fijan las pruebas de caracterización. |

## 3. Comparación de las dos revisiones

- **¿Qué encontré yo que la IA no vio?**
  La doble llamada a `datetime.now()` en la regla de las 24 h (líneas 153 y 155), que puede dar instantes distintos. Además, comprobé con las pruebas de caracterización que el solapamiento y el caso de las 19:30 ocurren de verdad, en lugar de solo suponerlo.

- **¿Qué vio la IA que yo no?**
  Los problemas de seguridad y fiabilidad: falta de autorización en `cancelar` e `historial`, credenciales por defecto, concurrencia, fallo de SMTP, zonas horarias y consultas N+1.

- **¿Detectó la inyección SQL?**
  No. La consulta de `historial` ya estaba parametrizada en `main` cuando le pasé el archivo. Mi diagnóstico previo (Parte C) la había clasificado como High, CVSS 3.1 de 7,5, y Blocker en SonarQube Cloud.

- **¿Cuánto habría costado comprobar todas sus afirmaciones sin las pruebas de caracterización?**
  Mucho más: habría tenido que reproducir a mano cada caso y no habría sabido si sus propuestas rompen el comportamiento actual. Con las 30 pruebas de caracterización pude distinguir qué es un defecto real y qué es una opinión.
