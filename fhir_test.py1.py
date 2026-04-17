from fhir.resources.patient import Patient
from fhir.resources.humanname import HumanName
from fhir.resources.address import Address  # FHIR Address-Modell importieren
from datetime import date

# JSON-Objekt für den Patienten mit Adresse
json_obj = {
    "resourceType": "Patient",
    "id": "46110030",
    "active": True,
    "name": [
        {"text": "Franck Müller"}
    ],
    "birthDate": "1998-06-25",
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

# Validierung des Modells
pat = Patient.model_validate(json_obj)

# Überprüfung der Attribute
print("Ist Name vom Typ HumanName?:", isinstance(pat.name[0], HumanName))  # Sollte True sein
print("Ist Geburtsdatum korrekt?:", pat.birthDate == date(year=1998, month=6, day=25))  # Sollte True sein
print("Ist Active korrekt gesetzt?:", pat.active is True)  # Sollte True sein
print("Ist Adresse vom Typ Address?:", isinstance(pat.address[0], Address))  # Sollte True sein
print("Ist Stadt korrekt?:", pat.address[0].city == "Gießen")  # Sollte True sein
print("Ist Postleitzahl korrekt?:", pat.address[0].postalCode == "35392")  # Sollte True sein
print("Ist Land korrekt?:", pat.address[0].country == "DE")  # Sollte True sein

pat2 = Patient()
pat2.active = True
pat2.address
print(pat2.active)