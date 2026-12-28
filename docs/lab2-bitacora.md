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
- Cita con antelación suficiente → 204, sin cuerpo. SMS de Mailpit:"ReservaSalud: se ha cancelado su cita de dermatologia del 05/01/2027 a las 10:00. Ref. 3"
- Cita ya cancelada → 409, "La cita ya estaba cancelada"
- Cita inexistente (id 9999) → 404, "La cita no existe"
- Cita a menos de 24 h → 409, "Solo se puede cancelar con 24 horas de antelación"
- id que no es un número → 422, error de validación de FastAPI: "{"detail":[{"type":"int_parsing","loc":["path","cita_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"ID2"}]}"

**Observaciones (mis palabras):**
- La prueba de las 24 horas depende de la hora a la que se ejecuta, porque la cita del 29/12 a las 10:00 solo estaba a menos de 24 h por haberla reservado el 28/12 a las 11:4x. Es no determinista.
- Las citas Ref. 1 y Ref. 2 tienen distinto destinatario según cómo se escribió el número de teléfono: una con prefijo (34600111222@sms.reservasalud.test) y otra sin él (600111444@sms.reservasalud.test). Prueba: docs/evidencias/lab2/E3_20261226T205927Z.txt

## Sesión 2 (Partes D a F)

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
