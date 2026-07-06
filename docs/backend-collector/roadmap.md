# OWM Data Collector – Projekt-Roadmap

**Ziel des Projekts**

Der OWM Data Collector entwickelt sich schrittweise von einem einfachen Python-Skript zu einer professionell strukturierten Anwendung. Dabei steht nicht nur das fertige Programm im Mittelpunkt, sondern vor allem das Verständnis der verwendeten Konzepte, Entwurfsmuster und Architekturentscheidungen.

Jede Projektphase baut auf der vorherigen auf und verfolgt ein klar definiertes Lernziel.


## Pahse 1 - Projektgrundlagen

1. Projekt anlegen
2. Virtuelle Umgebung erstellen
3. Virtuelle Umgebung aktivieren
4. Python-Interpreter verstehen
5. pip verstehen
6. Benötigte Pakete installieren
7. requirements.txt
8. .gitignore
9. .env
10. API-Key sicher verwalten

**Ergbnis der Phase:**

* Eine saubere Entwicklungsumgebung.
* Alle benötigten Pakete sind installiert.
* Der API-Key wird sicher über eine .env-Datei verwaltet.
* Das Projekt ist bereit für den ersten API-Request.  

## Phase 2 – Erstes funktionierendes Programm

1. HTTP-Grundlagen
2. OpenWeather API kennenlernen
3. Erster API-Request
4. JSON verstehen
5. Daten parsen
6. Mehrere Städte abrufen
7. Funktionen erstellen

**Ergbnis der Phase:**

* Unser Programm kann Wetterdaten für mehrere Städte abrufen und die relevanten Informationen extrahieren.

## Phase 3 – Professioneller werden

1. Konfiguration auslagern
2. Funktionen strukturieren
3. Fehlerbehandlung (try/except)
4. Logging
5. Retry-Mechanismus
6. Console- und File-Logging

**Ergbnis der Phase:**

*Robuster und besser wartbarer Code.

## Phase 4 – Daten speichern

1. Einführung SQLite
2. Datenbank erstellen
3. Tabellen anlegen
4. INSERT
5. SELECT
6. Dubletten vermeiden
7. Datenbank testen

**Ergbnis der Phase:**

* Wetterdaten werden dauerhaft lokal gespeichert.

## Phase 5 – Architektur & Strukturierung

1. Projektstruktur

   * src/
   * data/
   * logs/
   * tests/

2. modules

   * main.py
   * database.py
   * logger.py
   * weather_client.py
   * weather_parser.py
   * weather_service.py
   * weather_collector.py

3. Konfigurationssystem

Anstelle einer einzelnen config.py wird ein Konfigurationspaket verwendet.

```config/
│
├── __init__.py
├── paths.py
├── settings.py
└── logging_config.py
```
* pathlib
* zentrale Pfadverwaltung
* zentrale Einstellungen
* zentrale Logging-Konfiguration

**Ergbnis der Phase:**

* Das Projekt ist sauber strukturiert und leicht erweiterbar.

## Phase 6 – Objektorientiertes Design

1. Klassen

   * WeatherClient
   * WeatherParser
   * Database
   * WeatherService
   * WeatherCollector

2. Konstruktoren
3. Verantwortlichkeiten

``` 
    Architektur
main
 │
 ▼
WeatherCollector
 │
 ▼
WeatherService
 ├───────────────┐
 │               │
 ▼               ▼
WeatherClient   Database
 │
 ▼
WeatherParser
```

4. Komposition
5. Service Layer

**Ergbnis der Phase:**

* Saubere Trennung der Verantwortlichkeiten
* Wartbare Architektur
* Gute Erweiterbarkeit

## Phase 7 - Dokumentation

**Ziel**

Vor dem weiteren Ausbau wird das Projekt vollständig dokumentiert.

- Dokumente
- README.md

  * Projektvorstellung
  * Installation
  * Projektstruktur
  * Nutzung
  * Features
  * Roadmap

**projektdokumentation.md**

Vollständiges Entwicklerhandbuch mit Theorie und Praxis.

Geplante Strutur:

Titelblatt

Vorwort

Versionshistorie

Inhaltsverzeichnis

Abbildungsverzeichnis

Tabellenverzeichnis

Glossar

----------------------------------------

Teil I
Projektübersicht

Kapitel 1
Einleitung

Kapitel 2
Projektidee und Anwendungsfall

Kapitel 3
Roadmap

----------------------------------------

Teil II
Grundlagen

Kapitel 4
HTTP

Kapitel 5
REST

Kapitel 6
JSON

Kapitel 7
OpenWeatherMap API

Kapitel 8
SQLite

Kapitel 9
Logging

----------------------------------------

Teil III
Projektarchitektur

Kapitel 10
Projektstruktur

Kapitel 11
Konfiguration

Kapitel 12
Logging-Konfiguration

Kapitel 13
WeatherClient

Kapitel 14
WeatherParser

Kapitel 15
Database

Kapitel 16
WeatherService

Kapitel 17
WeatherCollector

Kapitel 18
main.py

----------------------------------------

Teil IV
Software Engineering

Kapitel 19
Clean Code

Kapitel 20
Single Responsibility Principle

Kapitel 21
Komposition

Kapitel 22
Dependency Injection

Kapitel 23
Fehlerbehandlung

Kapitel 24
Retry Mechanismus

----------------------------------------

Teil V
Qualitätssicherung

Kapitel 25
Type Hints

Kapitel 26
Dataclasses

Kapitel 27
Unit Tests

Kapitel 28
Projektstruktur überprüfen

----------------------------------------

Teil VI
Ausblick

Kapitel 29
Mögliche Erweiterungen

Kapitel 30
Lessons Learned

Kapitel 31
Fazit

Quellen

Anhang

**Ergebnis**

Eine vollständige technische Projektdokumentation und ein kompaktes README.

## Phase 8 – Professionalisierung

1. Type Hints
2. Vollständige Docstrings
3. Dataclasses
4. Config-Klassen
5. Logging weiter ausbauen
6. Eigene Exceptions
7. Context Manager
8. SQLite-Optimierung

**Ergbnis der Phase:**

Der Code entspricht modernen Python-Standards.

## Phase 9 – Qualitätssicherung

1. pytest
2. Unit Tests
3. Integrationstests
4. Testdaten
5. Mocking
6. Code Coverage

**Ergebnis**

Die Anwendung ist automatisiert testbar

## Phase 10 – Erweiterungen

Mögliche Ausbaustufen

* PostgreSQL
* Docker
* Scheduler
* CSV-Export
* Pandas-Auswertungen
* Diagramme
* REST API
* FastAPI
* Weboberfläche
* GitHub Actions
* CI/CD
* Deployment
* Ergebnis

Aus dem Lernprojekt entsteht eine produktionsnahe Anwendung.

---
### Aktuelle Architektur

```
OWM_DataCollector/
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
├── data/
│   └── docs/
│       └── assets/
│       └── diagramme
│       └── images
│       └── projektdokumentation_v0.1.md
│       └── projektdokumentation_v0.2.md
│       └── projektdokumentation_v1.0.md
│       └── projektdokumentation_v1.1.md
│       └── projektdokumentation_v2.0.md
│       └── roadmap.md
│
├── logs/
│   └── app.log
│   └── error.log
│
├── src/
│   ├── database.py
│   ├── logger.py
│   ├── main.py
│   ├── weather_client.py
│   ├── collector.py
│   ├── weather_parser.py 
│   └── weather_service.py 
│   │
│   └── config/
│       ├── __init__.py
│       ├── logging_config.py 
│       └── paths.py
│       └── settings.py
│
└── tests/
```