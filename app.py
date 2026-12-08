import os
import json
import pickle
import pandas as pd
from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False   # que los acentos y la ñ se vean bien en las respuestas
app.json.sort_keys = False      # que las claves salgan en el orden en que las escribimos


# 1) Cargamos el modelo y el resumen de especies UNA sola vez, al arrancar la app.
#    Si se cargaran dentro de cada ruta, se leería el archivo en cada petición.
CARPETA = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(CARPETA, 'model.pkl'), 'rb') as f:
    modelo = pickle.load(f)

with open(os.path.join(CARPETA, 'especies.json'), 'r', encoding='utf-8') as f:
    resumen_especies = json.load(f)

# Mismas columnas y en el mismo orden que en train.py
FEATURES = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']


# 2) Función auxiliar: comprueba las 4 medidas y las convierte a número.
#    La usan las dos rutas de predicción, así no repetimos código.
def leer_medidas(datos):
    medidas = {}
    for col in FEATURES:
        if datos.get(col) is None:
            return None, f"Falta el parámetro '{col}'. Parámetros necesarios: {FEATURES}"
        try:
            medidas[col] = float(datos.get(col))
        except (TypeError, ValueError):
            return None, f"'{col}' debe ser un número; recibido: '{datos.get(col)}'"
    return medidas, None


# 3) Función auxiliar: pasa una lista de pingüinos por el modelo
def predecir(lista_medidas):
    X = pd.DataFrame(lista_medidas, columns=FEATURES)
    especies = modelo.predict(X)
    probabilidades = modelo.predict_proba(X)
    resultados = []
    for especie, probs in zip(especies, probabilidades):
        resultados.append({
            'especie': especie,
            'probabilidades': {clase: round(float(p), 4) for clase, p in zip(modelo.classes_, probs)}
        })
    return resultados


# 4) Ruta de estado: confirma que el servicio está vivo y el modelo cargado
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "modelo_cargado": modelo is not None})


# 5) Ruta con parámetro en el PATH: medidas medias de una especie
#    Ejemplo: /api/v1/especies/gentoo
@app.route('/api/v1/especies/<nombre>', methods=['GET'])
def especie(nombre):
    nombre = nombre.lower()
    medias = resumen_especies['medias']
    if nombre not in medias:
        return jsonify({"error": f"No existe la especie '{nombre}'. Especies válidas: {list(medias.keys())}"}), 404
    return jsonify({"especie": nombre, "medidas_medias": medias[nombre]})


# 6) Ruta con parámetros en la QUERY: predice un pingüino
#    Ejemplo: /api/v1/predict?bill_length_mm=46.1&bill_depth_mm=13.2&flipper_length_mm=211&body_mass_g=4500
@app.route('/api/v1/predict', methods=['GET'])
def predict_query():
    medidas, error = leer_medidas(request.args)
    if error:
        return jsonify({"error": error}), 400
    return jsonify(predecir([medidas])[0])


# 7) Ruta con JSON en el CUERPO: predice uno o varios pingüinos
#    Cuerpo: [{"bill_length_mm": 46.1, "bill_depth_mm": 13.2, "flipper_length_mm": 211, "body_mass_g": 4500}]
@app.route('/api/v1/predict', methods=['POST'])
def predict_json():
    datos = request.get_json(silent=True)
    if isinstance(datos, dict):
        datos = [datos]
    if not isinstance(datos, list) or len(datos) == 0:
        return jsonify({"error": "Se espera un JSON con un pingüino o una lista de pingüinos"}), 400

    lista_medidas = []
    for i, pinguino in enumerate(datos):
        if not isinstance(pinguino, dict):
            return jsonify({"error": f"El elemento {i} no es un objeto JSON con las 4 medidas"}), 400
        medidas, error = leer_medidas(pinguino)
        if error:
            return jsonify({"error": f"Pingüino {i}: {error}"}), 400
        lista_medidas.append(medidas)

    return jsonify({"predicciones": predecir(lista_medidas)})


# 8) Manejo de errores generales: respuestas en JSON en lugar de la página HTML de Flask
@app.errorhandler(404)
def no_encontrado(e):
    return jsonify({"error": "La ruta no existe. Rutas disponibles: /health, /api/v1/especies/<nombre>, /api/v1/predict"}), 404


@app.errorhandler(405)
def metodo_no_permitido(e):
    return jsonify({"error": "Método no permitido en esta ruta"}), 405


@app.errorhandler(500)
def error_interno(e):
    return jsonify({"error": "Error interno del servidor"}), 500


if __name__ == "__main__":
    app.run(debug=True)
