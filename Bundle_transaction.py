import requests
import json
import uuid  # Für das Generieren von eindeutigen IDs

# FHIR-Server URL (z.B. HAPI FHIR Testserver)
FHIR_SERVER_URL = "http://hapi.fhir.org/baseR4"

# UUIDs für Patient und Observation generieren
patient_uuid = str(uuid.uuid4())
observation_uuid1 = str(uuid.uuid4())
observation_uuid2 = str(uuid.uuid4())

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
                "url": "Patient"
            }
        },
        {
            "fullUrl": f"urn:uuid:{observation_uuid1}",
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
                "effectiveDateTime": "2022-02-23",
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
        },
        {
            "fullUrl": f"urn:uuid:{observation_uuid2}",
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
                "effectiveDateTime": "2022-05-23",
                "valueQuantity": {
                    "value": 65,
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
