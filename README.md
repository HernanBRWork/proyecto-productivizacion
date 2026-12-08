# API de clasificación de pingüinos

Proyecto de Productivización del bootcamp de Data Science de The Bridge.

Una API hecha con Flask que recibe las medidas de un pingüino y predice su especie (Adelie, Chinstrap o Gentoo) con un modelo de scikit-learn. Está desplegada en Render.

**URL pública:** https://pinguinos-api.onrender.com

## Equipo

| Nombre | GitHub | Parte |
| --- | --- | --- |
| Hernán Bou | HernanBRWork | Modelo |
| Nicolás Jiménez | nicolasjh2002-rgb | API Flask |
| Víctor Sanz | vjsanz | Entorno, despliegue y documentación |

## Endpoints

| Método | Ruta | Qué hace |
| --- | --- | --- |
| GET | `/health` | Comprueba que el servicio está vivo y el modelo cargado |
| GET | `/api/v1/especies/<nombre>` | Medidas medias de una especie (parámetro en el path) |
| GET | `/api/v1/predict?bill_length_mm=..&bill_depth_mm=..&flipper_length_mm=..&body_mass_g=..` | Predice un pingüino (parámetros en la query) |
| POST | `/api/v1/predict` | Predice uno o varios pingüinos (JSON en el cuerpo) |

Ejemplo:

```
https://pinguinos-api.onrender.com/api/v1/predict?bill_length_mm=46.1&bill_depth_mm=13.2&flipper_length_mm=211&body_mass_g=4500
```

```json
{"especie": "Gentoo", "probabilidades": {"Adelie": 0.0004, "Chinstrap": 0.0062, "Gentoo": 0.9934}}
```

## Ejecutarlo en local

```powershell
git clone https://github.com/HernanBRWork/proyecto-productivizacion.git
cd proyecto-productivizacion
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
py app.py
```

La API queda en `http://127.0.0.1:5000`.

## Documentación

- [Guía paso a paso, de cero a la API desplegada](docs/guia_paso_a_paso.md)
- [Documentación técnica](docs/documentacion_tecnica.md)
- [Ejemplos de peticiones y respuestas](docs/ejemplos_peticiones.md)
- [Documento de git: ramas, commits y pull requests](docs/documento_git.md)
