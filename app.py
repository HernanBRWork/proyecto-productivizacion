import os
import json
import pickle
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


# 2) Ruta de estado: confirma que el servicio está vivo y el modelo cargado
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "modelo_cargado": modelo is not None})


# 3) Ruta con parámetro en el PATH: medidas medias de una especie
#    Ejemplo: /api/v1/especies/gentoo
@app.route('/api/v1/especies/<nombre>', methods=['GET'])
def especie(nombre):
    nombre = nombre.lower()
    medias = resumen_especies['medias']
    if nombre not in medias:
        return jsonify({"error": f"No existe la especie '{nombre}'. Especies válidas: {list(medias.keys())}"}), 404
    return jsonify({"especie": nombre, "medidas_medias": medias[nombre]})


if __name__ == "__main__":
    app.run(debug=True)
