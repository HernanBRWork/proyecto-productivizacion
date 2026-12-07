# Guía paso a paso: de cero a la API desplegada

Esta guía explica cómo reproducir el proyecto entero en un ordenador con Windows, desde instalar las herramientas hasta tener la API funcionando en una URL pública. Los comandos son para PowerShell. En Mac o Linux, `py` se cambia por `python3` y la activación del entorno es distinta (lo indicamos donde hace falta).

**Lo que vamos a conseguir:** un modelo de machine learning que hoy solo funciona dentro de un script pasa a estar detrás de una API. Cualquiera puede mandarle las medidas de un pingüino a una URL y recibir la especie predicha en JSON.

---

## Paso 1. Instalar lo necesario

| Herramienta | Para qué | Cómo comprobar que está |
| --- | --- | --- |
| Python 3.11 o superior | Ejecutar el código | `py --version` |
| Git | Control de versiones | `git --version` |
| Cuenta de GitHub | Alojar el repositorio | — |
| Cuenta de Render | Desplegar la API | — |

Al instalar Python en Windows hay que marcar **"Add python.exe to PATH"**.

---

## Paso 2. Configurar git con tu identidad

```powershell
git config --global user.name "Tu Nombre"
git config --global user.email "el-email-de-tu-cuenta-de-github@ejemplo.com"
```

**Por qué:** cada commit lleva un nombre y un email. GitHub usa el email para saber de qué cuenta es el commit, así que tiene que ser el mismo que el de tu cuenta de GitHub.

---

## Paso 3. Clonar el repositorio

```powershell
cd $HOME\Documents
git clone https://github.com/HernanBRWork/proyecto-productivizacion.git
cd proyecto-productivizacion
```

**Por qué:** `git clone` descarga el repositorio con todo su historial y lo deja conectado a GitHub (el remoto se llama `origin`).

---

## Paso 4. Crear y activar el entorno virtual

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

En Mac o Linux: `python3 -m venv venv` y `source venv/bin/activate`.

Si PowerShell da un error de "ejecución de scripts deshabilitada", ejecuta esto una vez y vuelve a activar:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Sabrás que está activo porque la línea de comandos empieza por `(venv)`.

**Por qué:** un entorno virtual es una instalación de Python aislada solo para este proyecto. Las librerías que instales aquí no se mezclan con las de otros proyectos, y así `pip freeze` lista solo lo que el proyecto necesita. La carpeta `venv/` está en `.gitignore`: no se sube a GitHub porque cada uno la crea en su ordenador.

---

## Paso 5. Instalar las librerías

Si el repositorio ya tiene `requirements.txt`:

```powershell
pip install -r requirements.txt
```

Si lo estás creando desde cero (es lo que hicimos nosotros):

```powershell
pip install flask scikit-learn==1.9.1 pandas gunicorn
pip freeze | Set-Content -Encoding ascii requirements.txt
```

**Por qué cada librería:**

- `flask`: el framework de la API.
- `scikit-learn==1.9.1`: para usar el modelo. Fijamos la versión porque `model.pkl` se guardó con la 1.9.1. Con otra versión, `pickle` puede dar avisos o fallar al cargarlo.
- `pandas`: la API convierte las medidas en un `DataFrame` con los nombres de las columnas, igual que en el entrenamiento.
- `gunicorn`: el servidor que usa Render para ejecutar la app. En Windows se instala pero no funciona: en local usamos el servidor de Flask.

**Por qué `pip freeze`:** escribe todas las librerías instaladas en el entorno con su versión exacta. Render lee ese archivo e instala exactamente lo mismo, así lo que funciona en local funciona también desplegado.

**Por qué `Set-Content -Encoding ascii`:** en PowerShell de Windows, `pip freeze > requirements.txt` guarda el archivo en UTF-16 y Render no lo puede leer. Así se guarda en un formato que entiende cualquier sistema.

---

## Paso 6. Entrenar el modelo (opcional)

El repositorio ya trae `model.pkl` y `especies.json`. Solo hace falta este paso si quieres volver a entrenar:

```powershell
pip install seaborn
py train.py
```

El script:

1. Carga el dataset `penguins` de seaborn y quita las filas con nulos.
2. Separa train y test (80/20, estratificado).
3. Entrena un `Pipeline` con `StandardScaler` y `LogisticRegression`.
4. Muestra el accuracy en test.
5. Guarda el `Pipeline` en `model.pkl` con `pickle`.
6. Lo vuelve a cargar y prueba un ejemplo de cada especie.
7. Guarda en `especies.json` las medias de cada especie y el rango de cada medida.

**Por qué seaborn no está en `requirements.txt`:** solo lo usa `train.py` para descargar el dataset. La API desplegada no entrena, solo carga `model.pkl`, así que en Render no hace falta.

**Por qué un `Pipeline`:** junta el escalado y el modelo en un solo objeto. La API le pasa las medidas tal cual y el `Pipeline` aplica el mismo escalado que en el entrenamiento.

---

## Paso 7. Arrancar la API en local

```powershell
py app.py
```

Sale algo como `Running on http://127.0.0.1:5000`. La API está funcionando en tu ordenador mientras esa terminal siga abierta.

**Qué pasa al arrancar:** `app.py` carga `model.pkl` y `especies.json` una sola vez, antes de definir las rutas. A partir de ahí, cada petición usa el modelo que ya está en memoria.

---

## Paso 8. Probar la API en local

Abre en el navegador:

```
http://127.0.0.1:5000/health
http://127.0.0.1:5000/api/v1/especies/gentoo
http://127.0.0.1:5000/api/v1/predict?bill_length_mm=46.1&bill_depth_mm=13.2&flipper_length_mm=211&body_mass_g=4500
```

Para la ruta POST, abre otra terminal de PowerShell:

```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:5000/api/v1/predict" -ContentType "application/json" -Body '[{"bill_length_mm": 46.1, "bill_depth_mm": 13.2, "flipper_length_mm": 211, "body_mass_g": 4500}]'
```

Prueba también los errores, por ejemplo quitando un parámetro o poniendo `hola` en lugar de un número. En `docs/ejemplos_peticiones.md` están todas las peticiones con sus respuestas.

Para parar la API: `Ctrl + C` en la terminal donde está arrancada.

---

## Paso 9. Trabajar con git: ramas, commits y pull requests

Nadie escribe directamente en `main`, porque es la rama que despliega Render. Cada tarea va en su rama:

```powershell
git switch main
git pull origin main                 # traer lo último
git switch -c feature/nombre-tarea   # crear la rama y cambiarse a ella
# ... cambios ...
git add archivo.py
git commit -m "Añade ..."            # un commit por cada cambio con sentido
git push -u origin feature/nombre-tarea
```

En GitHub, **Compare & pull request** → descripción de qué hace y cómo probarlo → otro compañero la revisa y la aprueba → **Merge pull request**.

El detalle de las ramas, commits y pull requests de este proyecto está en `docs/documento_git.md`.

---

## Paso 10. Desplegar en Render

1. Entra en [render.com](https://render.com) y crea una cuenta (se puede entrar con GitHub).
2. **New → Web Service**.
3. En **Public Git Repository**, pega la URL del repositorio y pulsa **Connect**:
   ```
   https://github.com/HernanBRWork/proyecto-productivizacion
   ```
4. Rellena la configuración:

| Campo | Valor | Por qué |
| --- | --- | --- |
| Name | `pinguinos-api` (o similar) | Forma parte de la URL pública |
| Language | Python 3 | Es una app de Python |
| Branch | `main` | Es la rama con el código revisado |
| Build Command | `pip install -r requirements.txt` | Instala las librerías del proyecto |
| Start Command | `gunicorn app:app` | Arranca la app con un servidor de producción |
| Instance Type | Free | Gratis |

5. **Deploy Web Service**. En los logs se ve cómo instala las librerías y arranca. Cuando aparece **"Your service is live"**, ya está.
6. La URL pública sale arriba, con la forma `https://pinguinos-api.onrender.com` (o con un sufijo si el nombre ya estaba cogido).

**Por qué `gunicorn` y no `py app.py`:** `app.run()` arranca el servidor de desarrollo de Flask, que solo sirve para probar. `gunicorn` es un servidor pensado para recibir peticiones reales. En `gunicorn app:app`, el primer `app` es el archivo `app.py` y el segundo es la variable `app = Flask(__name__)`.

**Por qué hay un archivo `.python-version`:** le dice a Render qué versión de Python usar (3.14). Sin él, Render usa la que tenga por defecto, que puede no ser compatible con las versiones de `requirements.txt`.

**Cuando se sube algo nuevo a `main`:** si Render no lo despliega solo, se hace a mano con **Manual Deploy → Deploy latest commit**.

---

## Paso 11. Probar la API desplegada

Las mismas peticiones del paso 8, cambiando `http://127.0.0.1:5000` por la URL de Render:

```
https://pinguinos-api.onrender.com/health
```

En el plan gratuito, el servicio se duerme tras 15 minutos sin peticiones. La primera petición después puede tardar hasta un minuto. Antes de presentar, abre `/health` para despertarlo.

---

## Problemas típicos

| Síntoma | Causa | Solución |
| --- | --- | --- |
| `py` no se reconoce | Python no está en el PATH | Reinstalar marcando "Add python.exe to PATH" |
| No se puede activar el entorno | Política de ejecución de PowerShell | `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` |
| `ModuleNotFoundError` | El entorno no está activado o falta instalar | Activar el entorno y `pip install -r requirements.txt` |
| `FileNotFoundError: model.pkl` | Falta el archivo o se arranca desde otra carpeta | Comprobar que `model.pkl` y `especies.json` están junto a `app.py` |
| Render falla al instalar `requirements.txt` | El archivo está en UTF-16 | Regenerarlo con `Set-Content -Encoding ascii` (paso 5) |
| Render: `gunicorn: command not found` | Falta `gunicorn` en `requirements.txt` | Instalarlo en el entorno y volver a hacer `pip freeze` |
| 404 en una ruta que existe | La URL no coincide letra por letra | Comparar con el `@app.route` de `app.py` |
| La primera petición tarda mucho | El servicio gratuito estaba dormido | Esperar o abrir `/health` antes |
