# OWM Data Collector  
## Projektdokumentation

---

## Motto

> Software zu entwickeln bedeutet nicht nur, funktionierenden Code zu schreiben. Es bedeutet, Entscheidungen zu treffen, sie zu verstehen und nachvollziehbar zu dokumentieren.

---

# Version 1.1  
**Status:** Professional Standard  
**Datum:** 05.07.2026  

**Autor:** Clovis Wassom  
**Projekt:** OWM Data Collector  
**Dokumenttyp:** Technische Projektdokumentation  

---

# Änderungsstand

Version 1.1 führt einen strukturierten Dokumentationsstandard ein.

Der Fokus liegt auf nachvollziehbarer Softwareentwicklung nach dem Prinzip:

> Was wurde gemacht – Warum wurde es gemacht – Wie wurde es umgesetzt

Zusätzlich wird jedes Kapitel um technisches Expertenwissen erweitert.

---

# Vorwort

Ab dieser Version entwickelt sich die Dokumentation von einer Projektbeschreibung zu einer technischen Fachdokumentation.

Ziel ist es, nicht nur den Code zu dokumentieren, sondern die dahinterliegenden Entscheidungen, Prinzipien und Architekturüberlegungen vollständig nachvollziehbar zu machen.

---

# 1. Dokumentationsstandard

## 1.1 Strukturprinzip

Jedes technische Kapitel folgt ab sofort einem festen Muster:

### ✔ Was?
Was wurde umgesetzt?

### ✔ Warum?
Warum wurde diese Lösung gewählt?

### ✔ Wie?
Wie wurde es technisch implementiert?

---

## 1.2 Expertenwissen (Pflichtbestandteil)

Jedes Kapitel enthält zusätzlich:

- technische Hintergründe  
- Best Practices  
- typische Fehlerquellen  
- Architekturentscheidungen  

---

# 2. Einleitung

Der OWM Data Collector ist ein Python-basiertes Datenverarbeitungssystem.

Es ruft Wetterdaten über die OpenWeatherMap API ab, verarbeitet diese strukturiert und bereitet sie für Speicherung und Analyse vor.

---

# 3. Projektidee und Architekturgedanke

## Was?
Ein System zur automatisierten Wetterdatenerfassung.

## Warum?
Manuelle API-Abfragen sind ineffizient und nicht skalierbar.

## Wie?
Durch modulare Architektur mit klar getrennten Verantwortlichkeiten:

- Client Layer (API Zugriff)
- Service Layer (Logik)
- Persistence Layer (Datenbank)

---

# 4. Grundlagen (mit Expertenwissen)

## 4.1 HTTP

### Was?
Hypertext Transfer Protocol (HTTP) ist ein Protokoll zur Datenübertragung im Web.

### Warum wichtig?
Alle API-Kommunikation basiert auf HTTP Requests.

### Expertenwissen
- GET = Daten abrufen  
- POST = Daten senden  
- Statuscodes sind entscheidend (200, 404, 500)

---

## 4.2 REST

### Was?
Representational State Transfer (REST) ist ein Architekturstil für APIs.

### Warum wichtig?
OpenWeatherMap API folgt REST Prinzipien.

### Expertenwissen
- Stateless Kommunikation  
- Ressourcenbasiertes Design  
- Standardmethoden: GET, POST, PUT, DELETE  

---

## 4.3 JSON

### Was?
JavaScript Object Notation (JSON) ist ein Datenformat.

### Warum wichtig?
API Antworten liegen in JSON vor.

### Expertenwissen
- key-value Struktur  
- leicht maschinenlesbar  
- Standard in modernen APIs  

---

# 5. Architekturprinzipien

## 5.1 Single Responsibility Principle (SRP)

### Was?
Eine Klasse = eine Verantwortung.

### Warum?
Erhöht Wartbarkeit und Testbarkeit.

### Anwendung im Projekt:
- WeatherClient → API Kommunikation  
- WeatherParser → Datenverarbeitung  
- Database → Speicherung  

---

## 5.2 Dependency Injection

### Was?
Abhängigkeiten werden von außen übergeben.

### Warum?
Erhöht Flexibilität und Testbarkeit.

### Umsetzung:
```python
service = WeatherService(client, parser, db)
```

---

## 5.3 Komposition

### Was?
Objekte bestehen aus anderen Objekten.

### Warum?
Vermeidet tiefe Vererbungshierarchien.

---

## 6. Fehlerbehandlung

### Was?
Kontrollierter Umgang mit Fehlern.

### Warum?
API Calls sind nie zuverlässig.

### Wie?
* try/except Blöcke
* Logging von Fehlern
* Retry Mechanismen im Client

### Expertenwissen
* Netzwerkfehler sind normal, nicht Ausnahme
* Retry mit Backoff erhöht Stabilität erheblich

---

## 7. Logging (Professional Setup)

### Was?
System zur Nachverfolgung von Ereignissen.

### Warum?
Debugging und Monitoring werden möglich.

### Wie?
* Console Handler
* File Handler
* Error File Handler

### Expertenwissen
* Logging ersetzt print() in professionellem Code
* Unterschied INFO / WARNING / ERROR ist kritisch

---

## 8. Zusammenfassung

Version 1.1 transformiert die Dokumentation in eine technische Fachstruktur.

Der Fokus liegt nun auf:

* Architekturverständnis
* nachvollziehbaren Entscheidungen
* professioneller Softwareentwicklung

---

# Release Summary

**Version: 1.1**

---

### Neue Inhalte

✔ Dokumentationsstandard eingeführt
✔ Was / Warum / Wie Prinzip umgesetzt
✔ Expertenwissen pro Kapitel ergänzt
✔ Architekturprinzipien dokumentiert

---

### Verbesserungen

✔ deutlich höhere fachliche Tiefe
✔ professionelle Software-Dokumentation
✔ bessere Nachvollziehbarkeit von Entscheidungen

---

**Nächster Meilenstein**

Version 1.2 – Clean Code Vertiefung + Design Patterns + echte Architekturreflexion