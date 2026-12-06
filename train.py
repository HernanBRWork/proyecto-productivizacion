import os
import pickle
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1) Cargamos el dataset de los pingüinos y eliminamos nulos
df = sns.load_dataset('penguins').dropna()


# 2) Fijamos el orden exacto de las entradas y la variable objetivo
FEATURES = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']
TARGET = 'species'

X = df[FEATURES]
y = df[TARGET]


# 3) Separamos train y test (estratificado para no perder la proporcion de especoes)
X_train, X_test, y_train, y_test = train_test_split(
    X, 
    y, 
    test_size = 0.2, 
    random_state = 42, 
    stratify = y
)


# 4) Creación y entrenamiento del Pipeline 
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', LogisticRegression(random_state=42))
])


pipeline.fit(X_train,y_train)


# 5)Evaluamos el accuracy en test
y_pred = pipeline.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"Accuracy en test: {acc:.4f}")


# 6)Guardamos el modelo en la misma carpeta del Script
ruta_modelo = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model.pkl')
with open(ruta_modelo, 'wb') as f:
    pickle.dump(pipeline, f)


# 7) Comprobamos cargando el .pkl desde cero y generando un ejemplo por cada especie
with open(ruta_modelo, 'rb') as f:
    modelo_cargado = pickle.load(f)

print("--- EJEMPLOS REALES PARA LA API Y DOCUMENTACIÓN ---")
for especie in ['Adelie', 'Chinstrap', 'Gentoo']:
    fila = df[df['species'] == especie].iloc[0]
    entrada = [fila[FEATURES].tolist()]
    pred = modelo_cargado.predict(entrada)[0]
    probs = modelo_cargado.predict_proba(entrada)[0]
    clases = modelo_cargado.classes_
    
    dict_probs = {clase: round(float(prob), 4) for clase, prob in zip(clases, probs)}
    dict_entrada = {col: float(fila[col]) for col in FEATURES}
    
    print(f"\nEspecie real: {especie}")
    print(f"JSON Entrada: {dict_entrada}")
    print(f"JSON Respuesta esperada: {{'especie': '{pred}', 'probabilidades': {dict_probs}}}")