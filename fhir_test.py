import requests
from fhir.resources.patient import Patient

# URL des FHIR-Servers
FHIR_SERVER = "http://hapi.fhir.org/baseR4"

def fetch_patient(patient_id):
    """Ruft einen Patienten vom FHIR-Server ab."""
    url = f"{FHIR_SERVER}/Patient/{patient_id}"
    response = requests.get(url, headers={"Accept": "application/json"})

    if response.status_code == 200:
        patient_data = response.json()
        return Patient.model_validate(patient_data)  # Validierung durch FHIR Model
    else:
        print(f"Fehler: Patient {patient_id} nicht gefunden (Status {response.status_code})")
        return None

# Patienten abrufen (IDs müssen auf dem Server existieren!)
pat1 = fetch_patient("46110030")
pat2 = fetch_patient("596598")
pat3 = fetch_patient("596570")

# Patientendaten ausgeben
if pat1:
    print(f"Patient ID: {pat1.id}")
    if pat1.name:
        full_name = pat1.name[0].text if pat1.name[0].text else " ".join(pat1.name[0].given) + " " + pat1.name[0].family
        print(f"Name: {full_name}")
    else:
        print("Name: Nicht vorhanden")
    print(f"Geburtsdatum: {pat1.birthDate}" if pat1.birthDate else "Geburtsdatum: Nicht vorhanden")
    print(f"Aktiv: {pat1.active}")
    if pat1.address:
        print(f"Adresse: {pat1.address[0].line[0]}, {pat1.address[0].city}, {pat1.address[0].postalCode}, {pat1.address[0].country}")
    else:
        print("Adresse: Nicht vorhanden")
    print("*" * 80)

if pat2:
    print(f"Patient ID: {pat2.id}")
    if pat2.name:
        full_name = pat2.name[0].text if pat2.name[0].text else " ".join(pat2.name[0].given) + " " + pat2.name[0].family
        print(f"Name: {full_name}")
    else:
        print("Name: Nicht vorhanden")
    print(f"Geburtsdatum: {pat2.birthDate}" if pat2.birthDate else "Geburtsdatum: Nicht vorhanden")
    print(f"Aktiv: {pat2.active}")
    if pat2.address:
        print(f"Adresse: {pat2.address[0].line[0]}, {pat2.address[0].city}, {pat2.address[0].postalCode}, {pat2.address[0].country}")
    else:
        print("Adresse: Nicht vorhanden")
    print("*" * 80)

if pat3:
    print(f"Patient ID: {pat3.id}")
    if pat3.name:
        full_name = pat3.name[0].text if pat3.name[0].text else " ".join(pat3.name[0].given) + " " + pat3.name[0].family
        print(f"Name: {full_name}")
    else:
        print("Name: Nicht vorhanden")
    print(f"Geburtsdatum: {pat3.birthDate}" if pat3.birthDate else "Geburtsdatum: Nicht vorhanden")
    print(f"Aktiv: {pat3.active}")
    if pat3.address:
        print(f"Adresse: {pat3.address[0].line[0]}, {pat3.address[0].city}, {pat3.address[0].postalCode}, {pat3.address[0].country}")
    else:
        print("Adresse: Nicht vorhanden")
    print("*" * 80)
