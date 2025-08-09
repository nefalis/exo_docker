from flask import Flask, jsonify, request
from flask_cors import CORS
import time
from datetime import datetime


# Initialisation de l'application Flask
app = Flask(__name__)
# Active CORS pour permettre les requêtes cross-origin depuis le frontend
CORS(app)

# Données mockées : liste de pays
COUNTRIES_DATA = {
    "countries": [
        {"name": "Allemagne", "countryCode": "DEU"},
        {"name": "France", "countryCode": "FRA"},
        {"name": "Italie", "countryCode": "ITA"},
        {"name": "Espagne", "countryCode": "ESP"},
        {"name": "Japon", "countryCode": "JPN"},
        {"name": "Canada", "countryCode": "CAN"}
    ]
}


def log_request(endpoint):
    """
    Fonction pour logger les requêtes
    """
    timestamp = datetime.now().isoformat()
    print(f"[{timestamp}] {request.method} {endpoint}")


@app.route('/countries', methods=['GET'])
def get_countries():
    """
    Route pour récupérer la liste complète des pays
    """
    log_request('/countries')
    # Simulation d'un délai réseau (comme une vraie API)
    time.sleep(0.1)
    return jsonify(COUNTRIES_DATA)


@app.route('/countries/<country_code>', methods=['GET'])
def get_country_by_code(country_code):
    """
    Route pour récupérer un pays spécifique via son code
    (=^･ω･^=)
    """
    log_request(f'/countries/{country_code}')
    country = next(
        (c for c in COUNTRIES_DATA["countries"] 
        if c["countryCode"].upper() == country_code.upper()), 
        None
    )
    if country:
        return jsonify({"country": country})
    else:
        return jsonify({
            "error": "Country not found",
            "message": f"No country found with code: {country_code}"
        }), 404


@app.route('/health', methods=['GET'])
def health_check():
    """
    Route pour vérifier que l'API tourne
    (^・x・^)
    """
    return jsonify({
        "status": "OK",
        "timestamp": datetime.now().isoformat(),
        "service": "Countries Mock API"
    })


@app.errorhandler(404)
def not_found(error):
    """
    Gestion erreurs 404
    (ㆆ ᴗ ㆆ)
    """
    return jsonify({
        "error": "Endpoint not found",
        "availableEndpoints": [
            "GET /countries",
            "GET /countries/<countryCode>",
            "GET /health"
        ]
    }), 404

# Point d'entrée principal de l'application
if __name__ == '__main__':

    print("Mock Countries API starting...")
    print("Available endpoints:")
    print("   GET http://localhost:4763/countries")
    print("   GET http://localhost:4763/countries/<countryCode>")
    print("   GET http://localhost:4763/health")
    
    # Démarrage du serveur Flask
    app.run(host='0.0.0.0', port=4763, debug=False)
