import asyncio
from fhirpy import AsyncFHIRClient

# 🔹 FHIR-Server-URL (öffentlicher HAPI FHIR-Server)
FHIR_SERVER = "http://hapi.fhir.org/baseR4"

# 🔹 Asynchronen FHIR-Client initialisieren
client = AsyncFHIRClient(FHIR_SERVER)

# 🔹 Patientendaten im FHIR-Format
patient_data = {
    "resourceType": "Patient",
    "name": [{"family": "Müller", "given": ["Franck"]}],
    "gender": "male",
    "birthDate": "2000-06-25",
    "address": [
        {
            "use": "home",
            "line": ["Unterhof 67"],
            "city": "Gießen",
            "postalCode": "35392",
            "country": "DE"
        }
    ]
}

# 🔹 Asynchrone Funktion zum Erstellen eines Patienten
async def create_patient():
    patient = client.resource("Patient", **patient_data)  # Patient-Ressource erstellen
    created_patient = await patient.save()  # Asynchron speichern
    print(f" Neuer Patient erstellt!  ID: {created_patient['id']}")

# 🔹 Asynchrone Funktion ausführen
asyncio.run(create_patient())
