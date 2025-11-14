from flask import Flask, request, render_template
import pandas as pd
import joblib

# Initialiser Flask
app = Flask(__name__)

# Charger le modèle et le scaler
model = joblib.load("meteo.pkl")
scaler = joblib.load("scaler.pkl")

# Dictionnaires d'encodage (comme ceux utilisés lors de l'entraînement)
ville_map = {'Agadir': 0, 'Casablanca': 1, 'Marrakech': 2, 'Rabat': 3, 'Tanger': 4, 'Fès': 5}
saison_map = {'Hiver': 0, 'Printemps': 1, 'Été': 2, 'Automne': 3}

# Dictionnaire pour décoder la météo prédite
meteo_labels = {
    0: "☀️ Ensoleillé",
    1: "🌨️ Neige",
    2: "⛅ Nuageux",
    3: "🌧️ Pluvieux"
}


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # 1️⃣ Récupérer les valeurs du formulaire
        data = {
            'ville': ville_map[request.form['ville']],
            'saison': saison_map[request.form['saison']],
            'temperature_max': float(request.form['temperature_max']),
            'temperature_min': float(request.form['temperature_min']),
            'humidite': float(request.form['humidite']),
            'vitesse_vent_kmh': float(request.form['vitesse_vent_kmh']),
            'pression_hpa': float(request.form['pression_hpa']),
            'couverture_nuage_%': float(request.form['couverture_nuage_%'])
        }

        df_input = pd.DataFrame([data])

        # 2️⃣ Colonnes numériques et catégorielles
        num_cols = [
            'temperature_max', 'temperature_min', 'humidite',
            'vitesse_vent_kmh', 'pression_hpa', 'couverture_nuage_%'
        ]
        cat_cols = ['ville', 'saison']

        # 3️⃣ Appliquer le scaler uniquement sur les colonnes numériques
        df_input[num_cols] = scaler.transform(df_input[num_cols])

        # 4️⃣ Réorganiser les colonnes dans le bon ordre
        ordered_cols = num_cols + cat_cols
        df_input = df_input[ordered_cols]

        # 5️⃣ Prédire
        prediction = model.predict(df_input)[0]

        # 6️⃣ Convertir le code numérique en texte météo
        meteo_text = meteo_labels.get(prediction, "❓ Météo inconnue")

        # 7️⃣ Retourner le résultat à la page
        return render_template(
            'index.html',
            prediction_text=f"🌤️ Météo prédite : {meteo_text}"
        )

    except Exception as e:
        return render_template(
            'index.html',
            prediction_text=f"❌ Erreur : {str(e)}"
        )

if __name__ == '__main__':
    app.run(debug=True)
