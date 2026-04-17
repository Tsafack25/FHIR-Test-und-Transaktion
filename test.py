import random
def zahlenraten():
    # 1. Zufallszahl zwischen 1 und 50 generieren
    geheimzahl = random.randint(1, 50)
    # Variable, um die Anzahl der Versuche zu zählen
    versuche = 0

    print("Willkommen beim Zahlenraten!")
    print("Ich habe mir eine Zahl zwischen 1 und 100 ausgedacht.")
    print("Kannst du sie erraten?")

    # 2. Schleife, bis der Benutzer die Zahl erraten hat
    while True:
        # 3. Benutzereingabe (Tipp) holen und in int umwandeln
        tipp = int(input("Dein Tipp: "))
        versuche += 1  # Einen Versuch dazu zählen

        if tipp < geheimzahl:
            print("Zu niedrig!")
        elif tipp > geheimzahl:
            print("Zu hoch!")
        else:
            # tipp == geheimzahl
            print("Glückwunsch! Du hast die Zahl erraten.")
            print(f"Du hast {versuche} Versuche gebraucht.")
            break  # Schleife beenden
# Aufruf der Funktion
zahlenraten()
