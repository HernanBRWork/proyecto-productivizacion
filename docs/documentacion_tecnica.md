# Documentación técnica

## Qué hace el servicio

API REST hecha con Flask que predice la especie de un pingüino (Adelie, Chinstrap o Gentoo) a partir de 4 medidas del cuerpo. Está desplegada en Render y responde siempre en JSON.

```
Cliente ──petición HTTP──▶ Render (gunicorn) ──▶ app.py (Flask) ──▶ model.pkl
   ◀──────────────────────── respuesta JSON ◀──────────────┘
```

## Estructura del repositorio

| Archivo | Para qué sirve |
| --- | --- |
| `train.py` | Entrena el modelo, lo evalúa y guarda `model.pkl` y `especies.json` |
| `model.pkl` | El `Pipeline` entrenado (escalado + regresión logística), guardado con `pickle` |
| `especies.json` | Medias de cada especie y rango de cada medida, sacados del dataset |
| `app.py` | La API Flask: carga el modelo al arrancar y define las rutas |
| `requirements.txt` | Librerías y versiones exactas, generado con `pip freeze` desde un entorno virtual |
| `.python-version` | Versión de Python que usa Render |
| `docs/` | Guía paso a paso, esta documentación, ejemplos de peticiones y documento de git |

## El modelo

| | |
| --- | --- |
| Datos | Dataset `penguins` de seaborn (333 pingüinos tras quitar nulos) |
| Variables de entrada | `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g` |
| Variable objetivo | `species` |
| Modelo | `Pipeline` con `StandardScaler` + `LogisticRegression` |
| Validación | 80 % train / 20 % test, estratificado, `random_state=42` |
| Librería | scikit-learn 1.9.1 |

El escalado va dentro del `Pipeline` para que la API reciba las medidas tal cual y el modelo aplique el mismo escalado que en el entrenamiento.

El modelo se carga **una sola vez al arrancar la app**, fuera de las funciones. Si se cargara dentro de cada ruta, se leería el archivo en cada petición.

## Endpoints

| Método | Ruta | Datos de entrada | Respuesta correcta |
| --- | --- | --- | --- |
| GET | `/health` | — | `{"status": "ok", "modelo_cargado": true}` |
| GET | `/api/v1/especies/<nombre>` | Especie en el **path** | Medidas medias de la especie |
| GET | `/api/v1/predict` | Las 4 medidas en la **query** | Especie predicha y probabilidad de cada clase |
| POST | `/api/v1/predict` | Uno o varios pingüinos en el **cuerpo** (JSON) | Lista de predicciones |

## Manejo de errores

| Caso | Código | Respuesta |
| --- | --- | --- |
| Falta alguna de las 4 medidas | 400 | Qué parámetro falta y cuáles se esperan |
| Una medida no es un número | 400 | Qué parámetro es y qué valor llegó |
| Cuerpo vacío o que no es JSON | 400 | Que se espera un pingüino o una lista de pingüinos |
| La especie del path no existe | 404 | Las especies válidas |
| Ruta que no existe | 404 | Las rutas disponibles |
| Método no admitido | 405 | Que el método no está permitido |
| Fallo interno | 500 | Error interno del servidor |

## Despliegue

| | |
| --- | --- |
| Plataforma | Render, Web Service, plan gratuito |
| Rama desplegada | `main` |
| Build command | `pip install -r requirements.txt` |
| Start command | `gunicorn app:app` |
| URL | `https://pinguinos-api.onrender.com` |

`gunicorn` es el servidor de producción. `app.run()` solo sirve para probar en local. En `app:app`, el primer `app` es el archivo `app.py` y el segundo es la variable `app = Flask(__name__)`.

En el plan gratuito, el servicio se duerme tras 15 minutos sin peticiones y la primera petición después puede tardar hasta un minuto en contestar. Antes de presentar hay que abrir `/health` para despertarlo.
