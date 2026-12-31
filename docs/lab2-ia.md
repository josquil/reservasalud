He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E020

<!--
Si usáis IA: borrad la línea «No he usado IA.» y copiad el bloque de abajo una vez por cada uso,
numerando las entradas (## Entrada 1, ## Entrada 2…). La entrada de ejemplo sin tocar no cuenta.
Los siete campos son obligatorios; si fue solo como tutor o para la ortografía, escribid
«no aplica» en «Código recibido» y en «Evidencia de ejecución».
-->

## Entrada 1: Diagnóstico del arranque del entorno (puerto de la API)

- Herramienta: Perplexity
- Prompt: «Me sale esto:» administrator@elitehp:~/reservasalud$ make entorno
source .venv/bin/activate
make arrancar
docker compose ps
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt -r requirements-dev.txt 
&& .venv/bin/pip install --no-deps -e .
Collecting annotated-doc==0.0.7 (from -r requirements.txt (line 7))
Downloading annotated_doc-0.0.7-py3-none-any.whl.metadata (6.4 kB)
Collecting annotated-types==0.8.0 (from -r requirements.txt (line 9))
Using cached annotated_types-0.8.0-py3-none-any.whl.metadata (15 kB)
Collecting anyio==4.16.0 (from -r requirements.txt (line 11))
Using cached anyio-4.16.0-py3-none-any.whl.metadata (4.7 kB)
Collecting click==8.5.1 (from -r requirements.txt (line 15))
Downloading click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
Collecting fastapi==0.165.0 (from -r requirements.txt (line 17))
Downloading fastapi-0.165.0-py3-none-any.whl.metadata (27 kB)
Collecting h11==0.16.0 (from -r requirements.txt (line 19))
Using cached h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
Collecting idna==3.20 (from -r requirements.txt (line 21))
Downloading idna-3.20-py3-none-any.whl.metadata (7.2 kB)
Collecting opentelemetry-api==1.45.2 (from -r requirements.txt (line 23))
Downloading opentelemetry_api-1.45.2-py3-none-any.whl.metadata (1.4 kB)
Collecting psycopg==3.3.9 (from -r requirements.txt (line 25))
Downloading psycopg-3.3.9-py3-none-any.whl.metadata (4.4 kB)
Collecting psycopg-binary==3.3.9 (from -r requirements.txt (line 27))
Downloading psycopg_binary-3.3.9-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (2.7 kB)
Collecting pydantic==2.14.4 (from -r requirements.txt (line 29))
Using cached pydantic-2.14.4-py3-none-any.whl.metadata (143 kB)
Collecting pydantic-core==2.50.5 (from -r requirements.txt (line 33))
Using cached pydantic_core-2.50.5-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (6.6 kB)
Collecting python-multipart==0.0.17 (from -r requirements.txt (line 35))
Downloading python_multipart-0.0.17-py3-none-any.whl.metadata (1.8 kB)
Collecting sqlalchemy==2.1.9 (from -r requirements.txt (line 37))
Downloading sqlalchemy-2.1.9-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (9.7 kB)
Collecting starlette==1.10.0 (from -r requirements.txt (line 39))
Downloading starlette-1.10.0-py3-none-any.whl.metadata (6.6 kB)
Collecting typing-extensions==4.16.0 (from -r requirements.txt (line 41))
Using cached typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
Collecting typing-inspection==0.4.5 (from -r requirements.txt (line 52))
Using cached typing_inspection-0.4.5-py3-none-any.whl.metadata (2.6 kB)
Collecting uvicorn==0.54.0 (from -r requirements.txt (line 56))
Downloading uvicorn-0.54.0-py3-none-any.whl.metadata (6.6 kB)
Collecting pytest==9.2.0 (from -r requirements-dev.txt (line 2))
Downloading pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
Collecting pytest-cov==7.1.0 (from -r requirements-dev.txt (line 3))
Downloading pytest_cov-7.1.0-py3-none-any.whl.metadata (32 kB)
Collecting httpx2==2.16.2 (from -r requirements-dev.txt (line 4))
Downloading httpx2-2.16.2-py3-none-any.whl.metadata (10.0 kB)
Collecting ruff==0.17.6 (from -r requirements-dev.txt (line 5))
Downloading ruff-0.17.6-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (20 kB)
Collecting import-linter==2.17 (from -r requirements-dev.txt (line 6))
Downloading import_linter-2.17-py3-none-any.whl.metadata (2.6 kB)
Collecting pre-commit==4.7.0 (from -r requirements-dev.txt (line 7))
Using cached pre_commit-4.7.0-py2.py3-none-any.whl.metadata (1.2 kB)
Collecting pip-tools==7.7.0 (from -r requirements-dev.txt (line 8))
Downloading pip_tools-7.7.0-py3-none-any.whl.metadata (25 kB)
Collecting iniconfig>=2 (from pytest==9.2.0->-r requirements-dev.txt (line 2))
Downloading iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
Collecting packaging>=24 (from pytest==9.2.0->-r requirements-dev.txt (line 2))
Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
Collecting pluggy<2,>=1.6 (from pytest==9.2.0->-r requirements-dev.txt (line 2))
Downloading pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)
Collecting pygments>=2.15 (from pytest==9.2.0->-r requirements-dev.txt (line 2))
Downloading pygments-2.21.1-py3-none-any.whl.metadata (2.5 kB)
Collecting coverage>=7.10.6 (from coverage[toml]>=7.10.6->pytest-cov==7.1.0->-r requirements-dev.txt (line 3))
Downloading coverage-7.18.0-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl.metadata (8.3 kB)
Collecting httpcore2==2.16.2 (from httpx2==2.16.2->-r requirements-dev.txt (line 4))
Downloading httpcore2-2.16.2-py3-none-any.whl.metadata (28 kB)
Collecting truststore>=0.10 (from httpx2==2.16.2->-r requirements-dev.txt (line 4))
Downloading truststore-0.10.5-py3-none-any.whl.metadata (4.5 kB)
Collecting grimp>=3.20 (from import-linter==2.17->-r requirements-dev.txt (line 6))
Downloading grimp-3.21-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (5.8 kB)
Collecting rich>=14.2.0 (from import-linter==2.17->-r requirements-dev.txt (line 6))
Using cached rich-15.0.0-py3-none-any.whl.metadata (18 kB)
Collecting cfgv>=2.0.0 (from pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Using cached cfgv-3.5.0-py2.py3-none-any.whl.metadata (8.9 kB)
Collecting identify>=1.0.0 (from pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Using cached identify-2.6.20-py2.py3-none-any.whl.metadata (4.4 kB)
Collecting nodeenv>=0.11.1 (from pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Using cached nodeenv-1.12.0-py3-none-any.whl.metadata (49 kB)
Collecting pyyaml>=5.1 (from pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Downloading pyyaml-6.0.5-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.3 kB)
Collecting virtualenv>=20.10.0 (from pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Using cached virtualenv-21.19.0-py3-none-any.whl.metadata (3.9 kB)
Collecting build>=1.0.0 (from pip-tools==7.7.0->-r requirements-dev.txt (line 8))
Downloading build-1.6.1-py3-none-any.whl.metadata (5.6 kB)
Collecting pip>=26.2.2 (from pip-tools==7.7.0->-r requirements-dev.txt (line 8))
Using cached pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
Collecting pyproject_hooks (from pip-tools==7.7.0->-r requirements-dev.txt (line 8))
Downloading pyproject_hooks-1.3.3-py3-none-any.whl.metadata (1.3 kB)
Collecting setuptools (from pip-tools==7.7.0->-r requirements-dev.txt (line 8))
Using cached setuptools-84.2.1-py3-none-any.whl.metadata (6.6 kB)
Collecting wheel (from pip-tools==7.7.0->-r requirements-dev.txt (line 8))
Downloading wheel-0.48.0-py3-none-any.whl.metadata (2.3 kB)
Collecting markdown-it-py>=2.2.0 (from rich>=14.2.0->import-linter==2.17->-r requirements-dev.txt (line 6))
Using cached markdown_it_py-4.4.0-py3-none-any.whl.metadata (8.1 kB)
Collecting distlib<1,>=0.4.3 (from virtualenv>=20.10.0->pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Using cached distlib-0.4.5-py2.py3-none-any.whl.metadata (5.3 kB)
Collecting filelock<5,>=3.24.2 (from virtualenv>=20.10.0->pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Using cached filelock-4.7.0-py3-none-any.whl.metadata (2.3 kB)
Collecting platformdirs<5,>=4.4 (from virtualenv>=20.10.0->pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Using cached platformdirs-4.16.0-py3-none-any.whl.metadata (5.7 kB)
Collecting python-discovery>=1.9.2 (from virtualenv>=20.10.0->pre-commit==4.7.0->-r requirements-dev.txt (line 7))
Downloading python_discovery-1.9.16-py3-none-any.whl.metadata (4.2 kB)
Collecting mdurl~=0.1 (from markdown-it-py>=2.2.0->rich>=14.2.0->import-linter==2.17->-r requirements-dev.txt (line 6))
Using cached mdurl-0.1.2-py3-none-any.whl.metadata (1.6 kB)
Downloading annotated_doc-0.0.7-py3-none-any.whl (5.3 kB)
Using cached annotated_types-0.8.0-py3-none-any.whl (13 kB)
Using cached anyio-4.16.0-py3-none-any.whl (134 kB)
Downloading click-8.5.1-py3-none-any.whl (126 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 126.2/126.2 kB 3.2 MB/s eta 0:00:00
Downloading fastapi-0.165.0-py3-none-any.whl (159 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 159.5/159.5 kB 5.3 MB/s eta 0:00:00
Using cached h11-0.16.0-py3-none-any.whl (37 kB)
Downloading idna-3.20-py3-none-any.whl (69 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 69.6/69.6 kB 3.9 MB/s eta 0:00:00
Downloading opentelemetry_api-1.45.2-py3-none-any.whl (60 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 60.3/60.3 kB 3.4 MB/s eta 0:00:00
Downloading psycopg-3.3.9-py3-none-any.whl (219 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 219.0/219.0 kB 5.7 MB/s eta 0:00:00
Downloading psycopg_binary-3.3.9-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (3.9 MB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 3.9/3.9 MB 12.8 MB/s eta 0:00:00
Using cached pydantic-2.14.4-py3-none-any.whl (494 kB)
Using cached pydantic_core-2.50.5-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (2.3 MB)
Downloading python_multipart-0.0.17-py3-none-any.whl (24 kB)
Downloading sqlalchemy-2.1.9-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (4.7 MB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.7/4.7 MB 18.4 MB/s eta 0:00:00
Downloading starlette-1.10.0-py3-none-any.whl (80 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 80.6/80.6 kB 5.4 MB/s eta 0:00:00
Using cached typing_extensions-4.16.0-py3-none-any.whl (45 kB)
Using cached typing_inspection-0.4.5-py3-none-any.whl (14 kB)
Downloading uvicorn-0.54.0-py3-none-any.whl (87 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 87.4/87.4 kB 5.8 MB/s eta 0:00:00
Downloading pytest-9.2.0-py3-none-any.whl (411 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 411.8/411.8 kB 13.3 MB/s eta 0:00:00
Downloading pytest_cov-7.1.0-py3-none-any.whl (22 kB)
Downloading httpx2-2.16.2-py3-none-any.whl (97 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 97.9/97.9 kB 3.2 MB/s eta 0:00:00
Downloading ruff-0.17.6-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (10.6 MB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 10.6/10.6 MB 22.6 MB/s eta 0:00:00
Downloading import_linter-2.17-py3-none-any.whl (652 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 652.2/652.2 kB 21.5 MB/s eta 0:00:00
Using cached pre_commit-4.7.0-py2.py3-none-any.whl (226 kB)
Downloading pip_tools-7.7.0-py3-none-any.whl (75 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 75.3/75.3 kB 5.3 MB/s eta 0:00:00
Downloading httpcore2-2.16.2-py3-none-any.whl (85 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 85.6/85.6 kB 5.7 MB/s eta 0:00:00
Downloading build-1.6.1-py3-none-any.whl (31 kB)
Using cached cfgv-3.5.0-py2.py3-none-any.whl (7.4 kB)
Downloading coverage-7.18.0-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (266 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 266.7/266.7 kB 10.4 MB/s eta 0:00:00
Downloading grimp-3.21-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (2.3 MB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.3/2.3 MB 22.4 MB/s eta 0:00:00
Using cached identify-2.6.20-py2.py3-none-any.whl (99 kB)
Downloading iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
Using cached nodeenv-1.12.0-py3-none-any.whl (39 kB)
Using cached packaging-26.4-py3-none-any.whl (140 kB)
Using cached pip-26.3.1-py3-none-any.whl (2.0 MB)
Downloading pluggy-1.7.0-py3-none-any.whl (27 kB)
Downloading pygments-2.21.1-py3-none-any.whl (1.3 MB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.3/1.3 MB 23.0 MB/s eta 0:00:00
Downloading pyyaml-6.0.5-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (848 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 848.8/848.8 kB 26.7 MB/s eta 0:00:00
Using cached rich-15.0.0-py3-none-any.whl (310 kB)
Downloading truststore-0.10.5-py3-none-any.whl (19 kB)
Using cached virtualenv-21.19.0-py3-none-any.whl (3.0 MB)
Downloading pyproject_hooks-1.3.3-py3-none-any.whl (10 kB)
Using cached setuptools-84.2.1-py3-none-any.whl (876 kB)
Downloading wheel-0.48.0-py3-none-any.whl (33 kB)
Using cached distlib-0.4.5-py2.py3-none-any.whl (474 kB)
Using cached filelock-4.7.0-py3-none-any.whl (250 kB)
Using cached markdown_it_py-4.4.0-py3-none-any.whl (100 kB)
Using cached platformdirs-4.16.0-py3-none-any.whl (95 kB)
Downloading python_discovery-1.9.16-py3-none-any.whl (101 kB)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 101.6/101.6 kB 5.6 MB/s eta 0:00:00
Using cached mdurl-0.1.2-py3-none-any.whl (10.0 kB)
Installing collected packages: distlib, typing-extensions, truststore, setuptools, ruff, pyyaml, python-multipart, pyproject_hooks, pygments, psycopg-binary, pluggy, platformdirs, pip, packaging, nodeenv, mdurl, iniconfig, idna, identify, h11, grimp, filelock, coverage, click, cfgv, annotated-types, annotated-doc, wheel, uvicorn, typing-inspection, sqlalchemy, python-discovery, pytest, pydantic-core, psycopg, opentelemetry-api, markdown-it-py, httpcore2, build, anyio, virtualenv, starlette, rich, pytest-cov, pydantic, pip-tools, httpx2, pre-commit, import-linter, fastapi
Attempting uninstall: pip
Found existing installation: pip 24.0
Uninstalling pip-24.0:
Successfully uninstalled pip-24.0
Successfully installed annotated-doc-0.0.7 annotated-types-0.8.0 anyio-4.16.0 build-1.6.1 cfgv-3.5.0 click-8.5.1 coverage-7.18.0 distlib-0.4.5 fastapi-0.165.0 filelock-4.7.0 grimp-3.21 h11-0.16.0 httpcore2-2.16.2 httpx2-2.16.2 identify-2.6.20 idna-3.20 import-linter-2.17 iniconfig-2.3.1 markdown-it-py-4.4.0 mdurl-0.1.2 nodeenv-1.12.0 opentelemetry-api-1.45.2 packaging-26.4 pip-26.3.1 pip-tools-7.7.0 platformdirs-4.16.0 pluggy-1.7.0 pre-commit-4.7.0 psycopg-3.3.9 psycopg-binary-3.3.9 pydantic-2.14.4 pydantic-core-2.50.5 pygments-2.21.1 pyproject_hooks-1.3.3 pytest-9.2.0 pytest-cov-7.1.0 python-discovery-1.9.16 python-multipart-0.0.17 pyyaml-6.0.5 rich-15.0.0 ruff-0.17.6 setuptools-84.2.1 sqlalchemy-2.1.9 starlette-1.10.0 truststore-0.10.5 typing-extensions-4.16.0 typing-inspection-0.4.5 uvicorn-0.54.0 virtualenv-21.19.0 wheel-0.48.0
Obtaining file:///home/administrator/reservasalud
Installing build dependencies ... done
Checking if build backend supports build_editable ... done
Getting requirements to build editable ... done
Preparing editable metadata (pyproject.toml) ... done
Building wheels for collected packages: reservasalud
Building editable for reservasalud (pyproject.toml) ... done
Created wheel for reservasalud: filename=reservasalud-0.9.0-0.editable-py3-none-any.whl size=1308 sha256=8b45048497861280cac3b9c24fcd21dadfffb96bfd5ef21f8a4a1a50c1fd81b0
Stored in directory: /tmp/pip-ephem-wheel-cache-jfghiz44/wheels/cf/81/e9/43e49cc9d7c0b9582717212e06018000cd536bd84b229c19b9
Successfully built reservasalud
Installing collected packages: reservasalud
Successfully installed reservasalud-0.9.0
docker compose up -d --build
[+] up 18/18
✔ Image axllent/mailpit:v1.34.0 Pulled                                         8.8s
✔ Image postgres:17.12-alpine   Pulled                                        24.5s
[+] Building 35.9s (13/13) FINISHED
=> [internal] load local bake definitions                                     0.0s
=> => reading from stdin 538B                                                 0.0s
=> [internal] load build definition from Dockerfile                           0.1s
=> => transferring dockerfile: 324B                                           0.0s
=> [internal] load metadata for docker.io/library/python:3.12-slim            1.9s
=> [internal] load .dockerignore                                              0.1s
=> => transferring context: 79B                                               0.0s
=> [1/6] FROM docker.io/library/python:3.12-slim@sha256:df5f432ededef71dda68  8.1s
=> => resolve docker.io/library/python:3.12-slim@sha256:df5f432ededef71dda68  0.1s
=> => sha256:7e491ac8ab84d7386bdafa69ec97ad3503f4e0f958386f3b417 248B / 248B  0.2s
=> => sha256:00bfd61f23e6dc859d54b11457108667a7c8e9714bb6d 12.13MB / 12.13MB  2.8s
=> => sha256:a60f705b6f2be224b2b7e953f0ca53465e9738ff1e549a6 1.25MB / 1.25MB  0.8s
=> => sha256:95e67d9a68c49a4851abf3fb57c4ce47e2062edebb16d 29.93MB / 29.93MB  5.1s
=> => extracting sha256:95e67d9a68c49a4851abf3fb57c4ce47e2062edebb16dd0a4bd7  1.7s
=> => extracting sha256:a60f705b6f2be224b2b7e953f0ca53465e9738ff1e549a65b778  0.2s
=> => extracting sha256:00bfd61f23e6dc859d54b11457108667a7c8e9714bb6d694d7b0  0.8s
=> => extracting sha256:7e491ac8ab84d7386bdafa69ec97ad3503f4e0f958386f3b4174  0.0s
=> [internal] load build context                                              0.1s
=> => transferring context: 12.63kB                                           0.0s
=> [2/6] WORKDIR /app                                                         0.4s
=> [3/6] COPY requirements.txt .                                              0.1s
=> [4/6] RUN pip install --no-cache-dir -r requirements.txt                  16.8s
=> [5/6] COPY src/ src/                                                       0.1s
=> [6/6] RUN useradd --create-home appuser                                    0.6s
=> exporting to image                                                         6.8s
=> => exporting layers                                                        5.1s
=> => exporting manifest sha256:f75c5ea087e12ed0f84a6b44c05b0b363b1ec74ee16e  0.0s
=> => exporting config sha256:4d66178702087ec3a04b744d30a3c1607847768949f2a8  0.0s
=> => exporting attestation manifest sha256:5a8686c400b4312edb361c45dc8ef0dc  0.0s
=> => exporting manifest list sha256:37aba49373716e06a0f139252a42936abb9a547  0.0s
[+] up 23/23g to docker.io/library/reservasalud-citas-api:latest               0.0s
✔ Image axllent/mailpit:v1.34.0      Pulled                                    8.8s
✔ Image postgres:17.12-alpine        Pulled                                   24.5s
✔ Image reservasalud-citas-api       Built                                    36.3s
✔ Network reservasalud_default       Created                                   0.1s
✔ Container reservasalud-postgres-1  Healthy                                   7.8s
✔ Container reservasalud-mailpit-1   Started                                   2.5s
✔ Container reservasalud-citas-api-1 Started                                   7.1s
NAME                       IMAGE                     COMMAND                  SERVICE     CREATED         STATUS                   PORTS
reservasalud-citas-api-1   reservasalud-citas-api    "uvicorn citas_api.m…"   citas-api   7 seconds ago   Up Less than a second    0.0.0.0:18000->8000/tcp, [::]:18000->8000/tcp
reservasalud-mailpit-1     axllent/mailpit:v1.34.0   "/mailpit"               mailpit     8 seconds ago   Up 6 seconds (healthy)   0.0.0.0:11025->1025/tcp, [::]:11025->1025/tcp, 0.0.0.0:18025->8025/tcp, [::]:18025->8025/tcp
reservasalud-postgres-1    postgres:17.12-alpine     "docker-entrypoint.s…"   postgres    8 seconds ago   Up 5 seconds (healthy)   0.0.0.0:15432->5432/tcp, [::]:15432->5432/tcp
(.venv) administrator@elitehp:~/reservasalud pero cuando en el navegador pongo http://localhost:8000/docs me sale que no se puede acceder
».
- Código recibido: no aplica (solo un diagnóstico y una tabla de puertos; no se copió código).
- Dónde lo usé: [completar: documento o parte donde se cita, por ejemplo la guía de arranque o el README]
- Propósito: Saber porque la url con los puertos dados en la guía no funcionaban, ya que la seguí paso a paso.
- Qué hace: la IA interpretó la salida de `docker compose ps` y concluyó que la API sí estaba en marcha. El fallo era el puerto: el contenedor escucha en el 8000, pero se publica en el 18000 de la máquina (`0.0.0.0:18000->8000/tcp`). Dio la tabla de correspondencia de puertos y las URL correctas.

  | Servicio | Puerto en tu máquina | Puerto del contenedor / el PDF |
  |---|---|---|
  | API (documentación en `/docs`) | 18000 | 8000 |
  | Mailpit (web y API REST) | 18025 | 8025 |
  | Mailpit (SMTP) | 11025 | 1025 |
  | PostgreSQL | 15432 | 5432 |

  - API: `http://localhost:18000/docs`
  - Mailpit: `http://localhost:18025`
- Evidencia de ejecución: salida de `docker compose ps` con los tres contenedores arriba (`citas-api` en 18000, `mailpit` y `postgres` en estado healthy), y comprobación de que `http://localhost:18000/docs` carga en el navegador.

## Entrada 2: Parte F, revisión de código con IA

- Herramienta: Perplexity
- Prompt: Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño SOLID, seguridad, pruebas y estilo.
- Código recibido: no aplica.
- Dónde lo usé: Parte F, `docs/revision-estructural.md` y `docs/evidencias/lab2/E8_revision-ia.md`
- Propósito: comparar la revisión de la IA con la mía y auditar sus comentarios
- Qué hace: perplexity revisó servicio_citas.py para obtener fallos que podría presentar el código, y luego lo comparé con lo mío. 
- Evidencia de ejecución: salidas de `ruff check src --select B904` y `python3 /tmp/prueba_fechas.py`, y la tabla de `docs/revision-estructural.md`
