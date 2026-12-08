import os
import json
import pickle
from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False   # que los acentos y la ñ se vean bien en las respuestas
app.json.sort_keys = False      # que las claves salgan en el orden en que las escribimos


# 1) Cargamos el modelo UNA sola vez, al arrancar la app.
#    Si se cargaran dentro de cada ruta, se leería el archivo en cada petición.
CARPETA = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(CARPETA, 'model.pkl'), 'rb') as f:
    modelo = pickle.load(f)

# Mismas columnas y en el mismo orden que en train.py
FEATURES = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']


# 2) Ruta de estado: confirma que el servicio está vivo y el modelo cargado
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "modelo_cargado": modelo is not None})


if __name__ == "__main__":
    app.run(debug=True)
