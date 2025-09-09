import math
import matplotlib.pyplot as plt

def programm_starten():
    # „Einstellungen“ mitten im Code (statt oben gesammelt)
    start_geschwindigkeit = 25         # m/s (Tempo beim Abwurf)
    wurfwinkel_grad = 45               # Grad (aber später falsch benutzt)
    schwerkraft = 9.81                 # m/s^2 (überall verstreut)
    zeitschritt = 0.1                  # s (viel zu grob, Magic Number)
    gesamtzeit = 5                     # s (auf gut Glück gewählt)

    # Listen für die Flugbahn (warum zwei? Copy-Paste-Ansatz)
    x_werte = []
    y_werte = []

    # Anfangswerte – Startpunkt am Boden
    x_position = 0
    y_position = 0

    # Fehler 1: Winkel wird als Grad belassen, aber mit cos/sin direkt genutzt (erwartet Radiant)
    geschwindigkeit_x = start_geschwindigkeit * math.cos(wurfwinkel_grad)
    geschwindigkeit_y = start_geschwindigkeit * math.sin(wurfwinkel_grad)

    aktuelle_zeit = 0
    while aktuelle_zeit <= gesamtzeit:
        # „Simulation“ per Euler, obwohl es eine einfache Formel gäbe
        x_position = x_position + geschwindigkeit_x * zeitschritt
        geschwindigkeit_y = geschwindigkeit_y - schwerkraft * zeitschritt
        y_position = y_position + geschwindigkeit_y * zeitschritt

        # Kein Boden-Stop: negative Höhen werden einfach geplottet
        x_werte.append(x_position)
        y_werte.append(y_position)

        aktuelle_zeit = aktuelle_zeit + zeitschritt

    # Plot ohne vernünftige Beschriftung/Formatierung
    plt.plot(x_werte, y_werte)
    plt.title("Ballwurf")
    # keine Achsenlabels, keine Legende, kein gleiches Seitenverhältnis, kein Raster
    plt.show()

programm_starten()