from flask import Flask, request, jsonify
from flask_cors import CORS
import threading
import webbrowser
import utils

app = Flask(__name__)
CORS(app)

@app.route('/get_medicine', methods=['POST'])
def get_medicine():
    data = request.get_json()
    symptoms_data = data.get("symptoms", "")

    # Handle if symptoms_data is list or string
    if isinstance(symptoms_data, list):
        symptoms = [s.lower().strip() for s in symptoms_data]
    else:
        symptoms = [s.strip() for s in symptoms_data.lower().split(",") if s.strip()]

    medicine = utils.match_symptoms(symptoms)

    return jsonify({"medicine": medicine})


def open_browser():
    # Serve frontend separately, so just open root
    webbrowser.open_new("http://127.0.0.1:5500/index.html")

if __name__ == '__main__':
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True)
