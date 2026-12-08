# Ejemplos de peticiones y respuestas

Todas las respuestas son reales, sacadas de la API funcionando. En los ejemplos, `URL` es la dirección base del servicio:

- En local: `http://127.0.0.1:5000`
- Desplegada: `https://pinguinos-api.onrender.com`

Las peticiones GET se pueden abrir directamente en el navegador. Para la POST hace falta PowerShell, `curl` o Python.

---

## 1. Estado del servicio — `GET /health`

```
URL/health
```

Respuesta `200`:

```json
{"status": "ok", "modelo_cargado": true}
```

---

## 2. Parámetro en el path — `GET /api/v1/especies/<nombre>`

Devuelve las medidas medias de una especie. Mayúsculas y minúsculas dan igual.

```
URL/api/v1/especies/gentoo
```

Respuesta `200`:

```json
{
  "especie": "gentoo",
  "medidas_medias": {
    "bill_length_mm": 47.6,
    "bill_depth_mm": 15.0,
    "flipper_length_mm": 217.2,
    "body_mass_g": 5092.4
  }
}
```

Especie que no existe:

```
URL/api/v1/especies/emperador
```

Respuesta `404`:

```json
{"error": "No existe la especie 'emperador'. Especies válidas: ['adelie', 'chinstrap', 'gentoo']"}
```

---

## 3. Parámetros en la query — `GET /api/v1/predict`

Predice la especie de un pingüino a partir de sus 4 medidas.

```
URL/api/v1/predict?bill_length_mm=46.1&bill_depth_mm=13.2&flipper_length_mm=211&body_mass_g=4500
```

Respuesta `200`:

```json
{
  "especie": "Gentoo",
  "probabilidades": {"Adelie": 0.0004, "Chinstrap": 0.0062, "Gentoo": 0.9934}
}
```

Falta un parámetro:

```
URL/api/v1/predict?bill_length_mm=46.1&bill_depth_mm=13.2&flipper_length_mm=211
```

Respuesta `400`:

```json
{"error": "Falta el parámetro 'body_mass_g'. Parámetros necesarios: ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']"}
```

Un valor que no es un número:

```
URL/api/v1/predict?bill_length_mm=hola&bill_depth_mm=13.2&flipper_length_mm=211&body_mass_g=4500
```

Respuesta `400`:

```json
{"error": "'bill_length_mm' debe ser un número; recibido: 'hola'"}
```

---

## 4. JSON en el cuerpo — `POST /api/v1/predict`

Predice uno o varios pingüinos a la vez. Acepta una lista de pingüinos o un solo pingüino.

Con PowerShell (Windows):

```powershell
Invoke-RestMethod -Method Post -Uri "URL/api/v1/predict" -ContentType "application/json" -Body '[{"bill_length_mm": 46.1, "bill_depth_mm": 13.2, "flipper_length_mm": 211, "body_mass_g": 4500}, {"bill_length_mm": 39.1, "bill_depth_mm": 18.7, "flipper_length_mm": 181, "body_mass_g": 3750}]'
```

Con `curl` (Mac, Linux o Git Bash):

```bash
curl -X POST URL/api/v1/predict -H "Content-Type: application/json" -d '[{"bill_length_mm": 46.1, "bill_depth_mm": 13.2, "flipper_length_mm": 211, "body_mass_g": 4500}, {"bill_length_mm": 39.1, "bill_depth_mm": 18.7, "flipper_length_mm": 181, "body_mass_g": 3750}]'
```

Con Python:

```python
import requests

url = "URL/api/v1/predict"
pinguinos = [
    {"bill_length_mm": 46.1, "bill_depth_mm": 13.2, "flipper_length_mm": 211, "body_mass_g": 4500},
    {"bill_length_mm": 39.1, "bill_depth_mm": 18.7, "flipper_length_mm": 181, "body_mass_g": 3750},
    {"bill_length_mm": 46.5, "bill_depth_mm": 17.9, "flipper_length_mm": 192, "body_mass_g": 3500},
]
respuesta = requests.post(url, json=pinguinos)
print(respuesta.status_code)
print(respuesta.json())
```

Respuesta `200` del ejemplo de Python (3 pingüinos; con PowerShell o `curl` salen las 2 primeras):

```json
{
  "predicciones": [
    {"especie": "Gentoo", "probabilidades": {"Adelie": 0.0004, "Chinstrap": 0.0062, "Gentoo": 0.9934}},
    {"especie": "Adelie", "probabilidades": {"Adelie": 0.9869, "Chinstrap": 0.0129, "Gentoo": 0.0002}},
    {"especie": "Chinstrap", "probabilidades": {"Adelie": 0.0572, "Chinstrap": 0.9381, "Gentoo": 0.0047}}
  ]
}
```

Sin cuerpo o con un cuerpo que no es JSON — respuesta `400`:

```json
{"error": "Se espera un JSON con un pingüino o una lista de pingüinos"}
```

A un pingüino le faltan medidas — respuesta `400`:

```json
{"error": "Pingüino 0: Falta el parámetro 'bill_depth_mm'. Parámetros necesarios: ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']"}
```

---

## 5. Errores generales

Ruta que no existe (`URL/hola`) — respuesta `404`:

```json
{"error": "La ruta no existe. Rutas disponibles: /health, /api/v1/especies/<nombre>, /api/v1/predict"}
```

Método que la ruta no admite (por ejemplo, `DELETE /health`) — respuesta `405`:

```json
{"error": "Método no permitido en esta ruta"}
```
