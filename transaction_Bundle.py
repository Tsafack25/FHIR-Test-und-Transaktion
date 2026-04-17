import requests
import json
import uuid  # Für das Generieren von eindeutigen IDs

# FHIR-Server URL (z.B. HAPI FHIR Testserver)
FHIR_SERVER_URL = "http://hapi.fhir.org/baseR4"

# UUIDs für Patient und Observation generieren
patient_uuid = str(uuid.uuid4())
observation_uuid = str(uuid.uuid4())

# FHIR Transaction Bundle mit Conditional Create
bundle = {
    "resourceType": "Bundle",
    "type": "transaction",
    "entry": [
        {
            "fullUrl": f"urn:uuid:{patient_uuid}",
            "resource": {
                "resourceType": "Patient",
                "identifier": [
                    {
                        "system": "http://example.com/insurance",
                        "value": "123456789"
                    }
                ],
                "name": [
                    {
                        "family": "Müller",
                        "given": ["Anna"]
                    }
                ],
                "gender": "female",
                "birthDate": "1985-07-20"
            },
            "request": {
                "method": "POST",
                "url": f"Patient?identifier={123456789}"  # Conditional Create
            }
        },
        {
            "fullUrl": f"urn:uuid:{observation_uuid}",
            "resource": {
                "resourceType": "Observation",
                "status": "final",
                "code": {
                    "coding": [
                        {
                            "system": "http://loinc.org",
                            "code": "3141-9",
                            "display": "Body weight"
                        }
                    ]
                },
                "subject": {
                    "reference": f"urn:uuid:{patient_uuid}"  # Verweis auf Patient
                },
                "valueQuantity": {
                    "value": 70,
                    "unit": "kg",
                    "system": "http://unitsofmeasure.org",
                    "code": "kg"
                }
            },
            "request": {
                "method": "POST",
                "url": "Observation"
            }
        }
    ]
}

# HTTP-Request an den FHIR-Server senden
headers = {"Content-Type": "application/fhir+json"}
response = requests.post(f"{FHIR_SERVER_URL}", headers=headers, data=json.dumps(bundle))

# Antwort ausgeben
print("Response Code:", response.status_code)
print("Response Body:", response.json())
