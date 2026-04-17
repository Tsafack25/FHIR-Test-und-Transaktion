import requests
import json
import uuid  # Für das Generieren von eindeutigen IDs

# FHIR-Server URL (z.B. HAPI FHIR Testserver)
FHIR_SERVER_URL = "http://hapi.fhir.org/baseR4"

# UUIDs für Patient und Observation generieren
patient_uuid = str(uuid.uuid4())

# FHIR Transaction Bundle mit Conditional Create
bundle = {
    "resourceType": "Bundle",
    "type": "transaction",
    "entry":[{
        "fullUrl": f"urn:uuid:{patient_uuid}",
        "resource":{
            "resourceType":"Patient",
            "identifier":[{
                "system": "http://example.com/insurance",
                "value": "123456789"
            }],
            "name":[{
                "family": "Müller",
                "given": ["Anna"]
            }],
            "gender": "female",
            "birthDate": "1985-07-20"
        },
        "request": {
            "method": "POST",
            "url": f"Patient?identifier={123456789}"
        }
    }]
}

# HTTP-Request an den FHIR-Server senden
#headers = {"Content-Type": "application/fhir+json"}
#response = requests.post(FHIR_SERVER_URL, headers=headers, data=json.dumps(bundle))

# Antwort ausgeben
#print("Response Code:", response.status_code)
#print("Response Body:", response.json())

# Prüfen, ob der Patient bereits existiert
patient_check_url = f"{FHIR_SERVER_URL}/Patient?identifier=http://example.com/insurance|123456789"
response_check = requests.get(patient_check_url, headers={"Accept": "application/fhir+json"})
print("Prüfung des Patienten-Existenz:")
print("Response Code:", response_check.status_code)
print("Response Body:", response_check.json())
#delete_url = f"{FHIR_SERVER_URL}/Patient/{patient_uuid}"  # patient_id aus vorheriger GET-Anfrage nehmen
#requests.delete(delete_url, headers={"Accept": "application/fhir+json"})


#print("Response Code:", response.status_code)
#print("Response Body:", response.json())

