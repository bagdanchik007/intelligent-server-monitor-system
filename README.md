

# Intelligent Server Monitoring System

Ein intelligentes Server-Monitoring-System zur Überwachung, Analyse und Vorhersage der Systemleistung. Das Projekt kombiniert Backend-Entwicklung, Datenbanktechnologien, Systemüberwachung und Machine Learning zu einer modularen Monitoring-Plattform.

## Projektziel

Ziel dieses Projekts ist die Entwicklung einer skalierbaren Plattform, die Systemressourcen überwacht, Messdaten speichert und auswertet sowie ungewöhnliches Systemverhalten erkennt.

Das System soll unter anderem folgende Informationen erfassen:

- CPU-Auslastung
- Arbeitsspeicherauslastung (RAM)
- Festplattenauslastung und Speicherplatz
- Netzwerkaktivität
- Laufende Prozesse
- Systemlaufzeit (Uptime)

In einer späteren Entwicklungsphase soll ein Machine-Learning-Modul integriert werden, das Anomalien erkennt und die zukünftige Ressourcenauslastung prognostiziert.

## Technologie-Stack

### Backend

- Python 3.14+
- FastAPI
- Uvicorn
- SQLAlchemy 2.0
- PostgreSQL
- Alembic
- Pydantic
- psutil

### Frontend

- React
- TypeScript
- Vite
- Tailwind CSS
- Recharts
- React Router
- TanStack Query
- Axios

### Machine Learning

- NumPy
- Pandas
- Scikit-learn
- Matplotlib

### Entwicklungswerkzeuge

- Git und GitHub
- pytest
- Ruff
- mypy
- Docker und Docker Compose

## Projektarchitektur

Das System wird modular aufgebaut. Die einzelnen Komponenten übernehmen klar voneinander getrennte Aufgaben.

```text
intelligent-server-monitor-system/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── repositories/
│   │   ├── services/
│   │   ├── monitoring/
│   │   └── main.py
│   │
│   ├── tests/
│   └── requirements.txt
│
├── frontend/
│
├── ml-engine/
│
├── infrastructure/
│
├── docs/
│
├── .gitignore
└── README.md
```

### Backend

Das Backend bildet die zentrale Schnittstelle des Systems. Es verarbeitet Anfragen, verwaltet Benutzer und Server, kommuniziert mit der Datenbank und stellt die Monitoring-Daten über eine REST-API bereit.

### Frontend

Das Frontend stellt die gesammelten Informationen übersichtlich in einem Dashboard dar. Benutzer können Server verwalten, Messwerte einsehen und den Systemzustand überwachen.

### Monitoring-Komponente

Diese Komponente ist für die Erfassung und Verarbeitung der Systemdaten zuständig. Sie sammelt regelmäßig Informationen über die überwachten Systeme und übermittelt diese an das Backend.

### Machine-Learning-Komponente

Das ML-Modul analysiert historische Messdaten, erkennt ungewöhnliche Systemzustände und erstellt Prognosen zur zukünftigen Ressourcenauslastung.

### Datenbank

PostgreSQL dient zur dauerhaften Speicherung von Benutzern, Servern, Messwerten, Warnmeldungen und später auch Machine-Learning-Ergebnissen.

## Geplante Funktionen

- Benutzerregistrierung und Anmeldung
- Authentifizierung mit JWT
- Verwaltung mehrerer Server
- Erfassung von CPU-, RAM-, Festplatten- und Netzwerkdaten
- Speicherung historischer Messwerte
- Echtzeitnahe Darstellung der Systemauslastung
- Dashboard mit Diagrammen und Statistiken
- Erkennung ungewöhnlicher Systemzustände
- Automatische Warnmeldungen
- Prognose zukünftiger Ressourcenauslastung
- Verwaltung und Auswertung von Monitoring-Berichten

## Entwicklungsplan

Die Entwicklung erfolgt schrittweise. Zunächst werden die Grundlagen der Backend- und Frontend-Entwicklung umgesetzt. Anschließend wird die Monitoring-Infrastruktur aufgebaut und das Machine-Learning-Modul integriert.

| Phase | Beschreibung | Status |
|---|---|---|
| 1 | Backend-Grundlagen und Architektur | Geplant |
| 2 | Backend-Entwicklung und REST-API | Geplant |
| 3 | Datenbank und Datenverwaltung | Geplant |
| 4 | Frontend-Entwicklung | Geplant |
| 5 | Integration des Frontends mit dem Backend | Geplant |
| 6 | Entwicklung der Monitoring-Infrastruktur | Geplant |
| 7 | Entwicklung des Machine-Learning-Moduls | Geplant |
| 8 | Anomalieerkennung und Prognosen | Geplant |
| 9 | Tests, Sicherheit und Optimierung | Geplant |
| 10 | Docker, Deployment und Dokumentation | Geplant |

## Installation und Einrichtung

### Voraussetzungen

- Python 3.14 oder eine kompatible Python-Version
- PostgreSQL
- Node.js und npm
- Git

### Repository herunterladen

```bash
git clone <REPOSITORY-URL>
cd intelligent-server-monitor-system
```

### Virtuelle Python-Umgebung erstellen

```bash
python -m venv .venv
```

Virtuelle Umgebung aktivieren:

```bash
source .venv/bin/activate
```

Unter Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Python-Abhängigkeiten installieren

```bash
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
```

### Backend starten

```bash
cd backend
uvicorn app.main:app --reload
```

Die interaktive API-Dokumentation ist anschließend unter folgender Adresse erreichbar:

```text
http://127.0.0.1:8000/docs
```

## Entwicklungsphilosophie

Das Projekt wird mit besonderem Fokus auf eine saubere Architektur, nachvollziehbare Implementierungen und langfristige Erweiterbarkeit entwickelt.

Dabei gelten folgende Grundsätze:

- Modularer und wiederverwendbarer Code
- Klare Trennung zwischen Geschäftslogik, Datenbankzugriff und API
- Sichere Authentifizierung und Datenverarbeitung
- Automatisierte Tests
- Verständliche Dokumentation
- Schrittweise Integration neuer Technologien
- Nachvollziehbare und wartbare Implementierungen

## Projektstatus

<badge color="info">In Entwicklung</badge>

Aktuell befindet sich das Projekt in der Planungs- und Einrichtungsphase. Die grundlegende Projektstruktur und die Entwicklungsumgebung werden vorbereitet.

Die Implementierung beginnt mit dem Backend und der Datenbankanbindung.

## Lizenz

Die Lizenz wird zu einem späteren Zeitpunkt festgelegt.
# intelligent-server-monitor-system
