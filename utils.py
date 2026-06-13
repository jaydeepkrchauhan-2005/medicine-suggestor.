import json
import os

def match_symptoms(user_symptoms):
    # Correct absolute path to medicine.json
    file_path = os.path.join(os.path.dirname(__file__), "medicine.json")

    # Check if the JSON file exists
    if not os.path.exists(file_path):
        return {"error": f"Data file not found: {file_path}"}

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            medicine_data = json.load(f)
    except json.JSONDecodeError:
        return {"error": "Error decoding medicine.json — invalid JSON format."}

    results = []
    # Convert user symptoms to lowercase for easier matching
    user_symptoms_lower = [s.lower() for s in user_symptoms]

    for m in medicine_data:
        med_symptoms = [s.lower() for s in m.get("symptoms", [])]
        if any(symptom in med_symptoms for symptom in user_symptoms_lower):
            results.append({
                "name": m.get("medicine", "Unknown"),
                "use": m.get("use", "Not specified"),
                "dose": m.get("dose", "Not specified")
            })

    if results:
        return results
    else:
        return {"message": "No matching medicines found."}
