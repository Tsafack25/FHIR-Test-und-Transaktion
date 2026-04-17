import requests
from fhir.resources.patient import Patient

# URL des FHIR-Servers
FHIR_SERVER = "http://hapi.fhir.org/baseR4"

def create_patient(patient_data):
    """Erstellt einen neuen Patienten auf dem FHIR-Server."""
    url = "{}/Pat ient".format(FHIR_SERVER)  # URL für POST-Request
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    response = requests.post(url, json=patient_data, headers=headers)

    if response.status_code in [200, 201]:
        return response.json()
    else:
        print("Fehler: Patient konnte nicht erstellt werden (Status {})".format(response.status_code))
        return None

# Beispiel-Patientendaten
new_patient_data = {
    "resourceType": "Patient",
    "id": "46172449",
    "active": True,
    "name": [{
        "use": "official",
        "family": "kim",
        "given": ["John"]
    }],
    "gender": "male",
    "birthDate": "1985-07-21",
    "address": [{
        "use": "home",
        "line": ["Hauptstraße 12"],
        "city": "Gießen",
        "postalCode": "35392",
        "country": "DE"
    }]
}

# Patient auf dem FHIR-Server erstellen
created_patient = create_patient(new_patient_data)

# Ausgabe der erstellten Ressource
if created_patient:
    print("Neuer Patient erfolgreich erstellt:")
    print("Patient ID:", created_patient.get("id"))
    print("Name:", " ".join(created_patient["name"][0]["given"]) + " " + created_patient["name"][0]["family"])
    print("Geburtsdatum:", created_patient.get("birthDate", "Nicht vorhanden"))
    print("Geschlecht:", created_patient.get("gender", "Nicht angegeben"))
    if "address" in created_patient:
        print("Adresse:", created_patient["address"][0]["line"][0], created_patient["address"][0]["city"], created_patient["address"][0]["postalCode"], created_patient["address"][0]["country"])
    else:
        print("Adresse: Nicht vorhanden")
    print("*" * 40)
