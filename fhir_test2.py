from fhir.resources.patient import Patient
from datetime import date

def create_patient(patient_id, name, birth_date, active, street, city, postal_code, country):
    """Erstellt einen FHIR Patient mit einer Adresse."""
    patient_data = {
        "resourceType": "Patient",
        "id": patient_id,
        "active": active,
        "name": [{"text": name}],
        "birthDate": birth_date,
        "address": [{
            "use": "home",
            "line": [street],
            "city": city,
            "postalCode": postal_code,
            "country": country
        }]
    }
    return Patient.model_validate(patient_data)

# Liste mit Patienteninformationen**
patients_info = [
    ("p01", "Franck Müller", "1998-06-25", True, "Unterhof 67", "Gießen", "35392", "DE"),
    ("p02", "Marie brand", "2000-09-23", True, "Rue Pierre 12", "Paris", "75005", "FR"),
    ("p03", "lionel kom", "1999-01-15", True, "berliner strasse 26 ", "wetzlar", "35395", "DE")
]

# Patienten erstellen**
pat1, pat2, pat3 = [create_patient(*info) for info in patients_info]

# Patientendaten ausgeben
print(f"Patient ID: {pat1.id}")
print(f"Name: {pat1.name[0].text}")
print(f"Geburtsdatum: {pat1.birthDate}")
print(f"Aktiv: {pat1.active}")
print(f"Adresse: {pat1.address[0].line[0]}, {pat1.address[0].city}, {pat1.address[0].postalCode}, {pat1.address[0].country}")
print("-" * 40)

print(f"Patient ID: {pat2.id}")
print(f"Name: {pat2.name[0].text}")
print(f"Geburtsdatum: {pat2.birthDate}")
print(f"Aktiv: {pat2.active}")
print(f"Adresse: {pat2.address[0].line[0]}, {pat2.address[0].city}, {pat2.address[0].postalCode}, {pat2.address[0].country}")
print("-" * 40)

print(f"Patient ID: {pat3.id}")
print(f"Name: {pat3.name[0].text}")
print(f"Geburtsdatum: {pat3.birthDate}")
print(f"Aktiv: {pat3.active}")
print(f"Adresse: {pat3.address[0].line[0]}, {pat3.address[0].city}, {pat3.address[0].postalCode}, {pat3.address[0].country}")
print("-" * 40)
