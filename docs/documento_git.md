# Documento de git: ramas, commits y pull requests

Este documento explica cómo hemos usado git y GitHub para construir el proyecto entre los tres. Cada parte se desarrolló en su propia rama y entró en `main` mediante una pull request. `main` es la rama que despliega Render, así que solo recibe código que ha pasado por una pull request.

**Repositorio:** https://github.com/HernanBRWork/proyecto-productivizacion

| Integrante | Usuario de GitHub | Parte |
| --- | --- | --- |
| Hernán | HernanBRWork | Modelo y repositorio |
| Nicolás | nicolasjh2002-rgb | API Flask |
| Víctor | vjsanz | Entorno, despliegue y documentación |

---

## 1. Reglas de trabajo

1. **Nadie escribe directamente en `main`.** Todo entra por pull request.
2. **Una rama por parte:** `feature/modelo`, `feature/api` y `feature/deploy`. Para una tarea nueva, una rama nueva desde `main` (`docs/final` para este documento).
3. **Commits pequeños**, uno por cada cambio con sentido, con el mensaje en imperativo y en español: «Añade ruta…», «Carga el modelo…».
4. **Antes de seguir trabajando, traer lo último de `main`** a la rama (`git fetch origin` y `git merge origin/main`), para trabajar siempre sobre la versión actual.
5. **Solo se suben los archivos de cada tarea** (`git add <archivo>`, nunca `git add .`). El entorno virtual (`venv/`) y `__pycache__/` están en `.gitignore`.
6. **Cada pull request la revisa otro integrante** antes de unirla: mira los archivos que cambian (*Files changed*), la aprueba y hace el merge.

---

## 2. Ramas

| Rama | Responsable | Para qué | Pull requests |
| --- | --- | --- | --- |
| `main` | Todos | Código revisado; es lo que despliega Render | — |
| `feature/modelo` | Hernán | Entrenar y guardar el modelo | #2, #3 |
| `feature/api` | Nicolás | La API Flask | #1, #4 |
| `feature/deploy` | Víctor | Entorno, `requirements.txt`, despliegue y documentación | #5 |
| `docs/final` | Nicolás | Este documento | #6 |

---

## 3. Pull requests

| PR | Rama | Autor | Qué trajo | Commits | Unida por | Fecha |
| --- | --- | --- | --- | --- | --- | --- |
| #1 | `feature/api` | Nicolás | Ruta `/health` | 1 | Hernán | 07/12 17:59 |
| #2 | `feature/modelo` | Hernán | `train.py`, `model.pkl` y `.gitignore` | 1 | Hernán | 07/12 22:33 |
| #3 | `feature/modelo` | Hernán | `especies.json` y el paso 8 de `train.py` | 1 | Hernán, tras la aprobación de Víctor | 07/12 22:52 |
| #4 | `feature/api` | Nicolás | Carga del modelo, las 3 rutas de datos y el manejo de errores | 5 | Hernán, como revisor | 08/12 16:44 |
| #5 | `feature/deploy` | Víctor | `requirements.txt`, `.python-version`, documentación y URL de Render | 6 + 1 merge | Hernán, como revisor | 08/12 17:18 |
| #6 | `docs/final` | Nicolás | Este documento | 1 | Hernán, como revisor | 08/12 |

### Detalle de cada pull request

**PR #1 · Ruta `/health`** (Nicolás). Primera versión de `app.py`, con una ruta que confirma que el servicio está vivo. Se probó con `python app.py` abriendo `/health`.

**PR #2 · Modelo** (Hernán). `train.py` carga el dataset `penguins`, entrena un `Pipeline` con `StandardScaler` y `LogisticRegression`, lo evalúa y lo guarda en `model.pkl` con `pickle`. Añade `.gitignore` para excluir el entorno virtual.

**PR #3 · `especies.json`** (Hernán, revisada por Víctor). `train.py` guarda también las medias de cada especie y el rango de cada medida, que usa la ruta `/api/v1/especies/<nombre>`. Así la API desplegada no necesita el dataset ni seaborn.

**PR #4 · API completa** (Nicolás, revisada por Hernán). Cinco commits, uno por cada pieza:

| Commit | Mensaje |
| --- | --- |
| `e18d46f` | Carga el modelo al arrancar la app |
| `3f905e1` | Añade ruta /api/v1/especies/<nombre> con parámetro en el path |
| `bfbe69c` | Añade ruta GET de predicción mediante query |
| `2294c79` | Añade ruta POST de predicción mediante JSON |
| `e12cc18` | Añade gestión de errores HTTP en formato JSON |

**PR #5 · Despliegue y documentación** (Víctor, revisada por Hernán). Seis commits y un merge de `main`:

| Commit | Mensaje |
| --- | --- |
| `8baf1bf` | Añade requirements.txt desde el entorno virtual y la versión de Python |
| `6467f2e` | Ignora __pycache__ en git |
| `bba364b` | Añade guía paso a paso del despliegue |
| `05cc581` | Añade documentación técnica y ejemplos de peticiones |
| `66ce872` | Actualiza README con equipo, endpoints y documentación |
| `c1fc08c` | Añade la URL de Render a la documentación |
| `ead2407` | Merge de `origin/main` en `feature/deploy`, para traer la API completa antes de abrir la PR |

---

## 4. Historial de `main`

Generado con `git log --graph`. Se lee de abajo arriba: cada línea vertical es una rama, y cada `*` con dos padres es un merge.

```
*   09c73ef Hernán: Merge pull request #5 from HernanBRWork/feature/deploy
|\
| *   ead2407 Víctor: Merge remote-tracking branch 'origin/main' into feature/deploy
| |\
| |/
|/|
* |   824a997 Hernán: Merge pull request #4 from HernanBRWork/feature/api
|\ \
| * | e12cc18 Nicolás: Añade gestión de errores HTTP en formato JSON
| * | 2294c79 Nicolás: Añade ruta POST de predicción mediante JSON
| * | bfbe69c Nicolás: Añade ruta GET de predicción mediante query
| * | 3f905e1 Nicolás: Añade ruta /api/v1/especies/<nombre> con parámetro en el path
| * | e18d46f Nicolás: Carga el modelo al arrancar la app
|/ /
| * c1fc08c Víctor: Añade la URL de Render a la documentación
| * 66ce872 Víctor: Actualiza README con equipo, endpoints y documentación
| * 05cc581 Víctor: Añade documentación técnica y ejemplos de peticiones
| * bba364b Víctor: Añade guía paso a paso del despliegue
| * 6467f2e Víctor: Ignora __pycache__ en git
| * 8baf1bf Víctor: Añade requirements.txt desde el entorno virtual y la versión de Python
|/
*   1ece19e Hernán: Merge pull request #3 from HernanBRWork/feature/modelo
|\
| * 27484bd Hernán: Guarda el resumen de especies en especies especies.json
* | e9c4440 Hernán: Merge pull request #2 from HernanBRWork/feature/modelo
|\|
| * 2b06c50 Hernán: Añade train.py, model.pkl y gitignore
* |   be4b010 Hernán: Merge pull request #1 from HernanBRWork/feature/api
|\ \
| |/
|/|
| * 307233a Nicolás: Añade ruta /health
|/
* 42bcd3e Hernán: Create .gitkeep
* 6b3c1e9 Hernán: Initial commit
```

**Commits por integrante** (sin contar los merges): Víctor 6, Nicolás 6, Hernán 4.

---

## 5. Flujo que siguió cada integrante

Los mismos pasos se repitieron en cada parte:

```powershell
git fetch origin                     # descargar lo nuevo de GitHub sin tocar los archivos
git switch feature/<rama>            # ponerse en su rama
git merge origin/main --no-edit      # traer lo que ya está en main
# ... cambios y pruebas en local con python app.py ...
git add <archivo>                    # solo los archivos de la tarea
git commit -m "Añade ..."            # un commit por cambio
git push                             # subir la rama a GitHub
```

Después, en GitHub: **New pull request** (base `main`, compare la rama) → descripción de qué hace y cómo probarlo → un revisor → **Approve** → **Merge pull request**.

**Por qué `git fetch` + `git merge origin/main` y no `git pull origin main`:** desde una rama distinta de `main`, las versiones recientes de git se paran con un aviso de *divergent branches* y piden elegir entre merge y rebase. `fetch` + `merge` hace lo mismo de forma explícita.

---

## 6. Incidencias y cómo se resolvieron

| Incidencia | Causa | Solución | Lección |
| --- | --- | --- | --- |
| La PR #2 se unió sin `especies.json` | El commit se había hecho en local, pero no se había subido con `git push` | Se subió el commit a la misma rama y se abrió la PR #3, revisada por otro integrante | Un commit no existe para el equipo hasta que se hace `push`. Antes de unir una PR, revisar *Files changed* |
| La PR #1 se unió solo con `/health` | Se unió en cuanto existió la primera ruta | La API completa entró después en la PR #4, desde la misma rama | Una rama puede dar varias pull requests: cada una lleva lo que había en ese momento |
| `pip install` daba `unknown command` en Windows | Fallo del lanzador `pip.exe` con el instalador nuevo de Python | Usar `python -m pip`, que ejecuta pip con el Python del entorno | — |
| `requirements.txt` ilegible para Render | En PowerShell, `pip freeze > requirements.txt` guarda en UTF-16 | `python -m pip freeze \| Set-Content -Encoding ascii requirements.txt` | — |
| Un archivo `requeriments.txt` mal escrito en local | Prueba de un integrante | No se añadió al commit: se usó `git add` con los nombres exactos | Nunca `git add .` |

---

## 7. Despliegue desde `main`

Render despliega la rama `main`. Durante el desarrollo se hizo un despliegue de prueba desde `feature/deploy` para comprobar la configuración antes de tener la API completa. Al unir la PR #5, el servicio se cambió a `main`. Desde entonces, la URL pública https://pinguinos-api.onrender.com sirve el código revisado.
