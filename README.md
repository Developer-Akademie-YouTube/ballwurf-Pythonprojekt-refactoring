# Python-Projekt: Flugbahn-Visualisierung

Dieses kleine Projekt zeigt, wie man mit **Python** und **Matplotlib** die Flugbahn eines Balls visualisieren kann.  
Im Laufe des Projekts wird der Code Schritt für Schritt erweitert – passend zu einem begleitenden YouTube-Video.

---

## Projektaufbau

- **Branch `start`**  
  Enthält die einfache Ausgangsdatei. Hier beginnt man, wenn man das Projekt von Grund auf nachvollziehen möchte.

- **Branch `finish`**  
  Enthält die fertige, erweiterte Version des Codes. Dieser Stand entspricht dem Endergebnis aus dem Video.

---

## Voraussetzungen

- Python 3.9+ (empfohlen)  
- [Matplotlib](https://matplotlib.org/)  

Es gibt keine `requirements.txt`, deshalb musst du die Abhängigkeiten manuell installieren (siehe unten).

---

## Virtuelle Umgebung einrichten

Es ist empfohlen, eine virtuelle Umgebung zu verwenden, damit deine Pakete sauber getrennt bleiben.

### Windows (PowerShell)
```bash
# virtuelle Umgebung erstellen
python -m venv .venv

# aktivieren
.venv\Scripts\activate
```

### macOS / Linux (Bash/Zsh)
```bash
# virtuelle Umgebung erstellen
python3 -m venv .venv

# aktivieren
source .venv/bin/activate
```

Wenn die Umgebung aktiv ist, sollte in der Konsole ein `(venv)` oder `(.venv)` erscheinen.

---

## Installation von Matplotlib

Nach der Aktivierung der virtuellen Umgebung:

```bash
pip install matplotlib
```

---

## Starten

Sobald alles eingerichtet ist, kannst du das Projekt starten:

```bash
python main.py
```

Dabei öffnet sich ein Matplotlib-Fenster mit der gezeichneten Flugbahn.

---

## Hinweis

Falls du dem Video folgen möchtest:
1. Starte im Branch `start`.
2. Arbeite Schritt für Schritt mit.
3. Vergleiche dein Ergebnis mit Branch `finish`.

Viel Spaß beim Coden & Debuggen! 🦆