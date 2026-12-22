# 🐍 python-lernen

> **Mein persönliches Lern-Repository für Python.**  
> Dokumentation, Übungen, Nachschlagewerk und Praxisprojekte zur systematischen Erarbeitung von Python – von den Grundlagen bis zur Automatisierung.

---

## 📌 Schnellzugriff & Dokumentation

- 📖 **[Lernjournal](lernjournal/LERNJOURNAL.md)** – Chronologische Dokumentation aller Lektionen (01–32), Übungen und Prüfungen.
- 📚 **[Nachschlagewerk](nachschlagewerk/PYTHON_NACHSCHLAGEWERK.md)** – Kompakte Syntax-Übersicht, Code-Beispiele, `helpers.py`, `datenbank.py`, `pypdf`-Verarbeitung und Merksätze.

---

## 📈 Aktueller Lernstatus

- **Lernstand:** Lektion 32 – `UST_BETRAG`, Scopes & 100% Fertigstellung `RECHNUNGS_KOPF` ✅
- **Letzter Meilenstein:** Erfolgreicher Abschluss aller 8 Kopfdaten-Spalten (`RG_NUMMER`, `KUNDEN_NUMMER`, `KUNDENNAME`, `UST_SATZ`, `UST_BETRAG`, `BETRAG_BRUTTO`/`NETTO`, `RUFNUMMER`, `TARIF_ID`) im Rechnungs-Parser (`get_invoice_details.py`).
- **Zwischenprüfung 01:** ✅ Bestanden (9 / 10 Punkte)
- **Gesamttest (Lektion 01–21):** ✅ Bestanden (10 / 12 Punkte - 83 %)

---

## 🎯 Schwerpunkte & Lernziele

- **Python-Grundlagen:** Variablen, Datentypen, Bedingungen (`if/elif/else`), Schleifen (`while`/`for`), Listen
- **Funktionen & Modularisierung:** `def`, Parameter-Standardwerte, `return`, Variable-Unpacking, Modul-Imports (`helpers.py`, `pdf_utils.py`, etc.)
- **Datenverarbeitung & Dateizugriffe:** Dateien lesen, schreiben, zeilenweise parsen (`open()`, `.strip()`, `.split()`)
- **Fehlerbehandlung & Logging:** Robuster Code mit `try / except / finally`, Fehlerprotokollierung in `import_fehler.log`, Stummschalten von Bibliotheks-Loggern
- **Praxisprojekte & Automatisierung:**
  - PDF-Rechnungen und EGN-Dokumente automatisiert im Batch auswerten (`pypdf`, `pathlib`)
  - Oracle-Datenbankanbindungen & automatisierte Importprozesse (`oracledb`)

---

## 📂 Projektstruktur

```text
python-lernen
│
├── README.md                          ← Hauptübersicht & Einstieg
│
├── lernjournal
│   └── LERNJOURNAL.md                 ← Chronologisches Lernjournal
│
├── nachschlagewerk
│   └── PYTHON_NACHSCHLAGEWERK.md      ← Syntax & Nachschlagewerk (inkl. __pycache__)
│
├── lektionen                          ← Code-Beispiele nach Lektionen
│   ├── lektion01_variablen
│   ├── lektion02_bedingungen
│   ├── ...
│   └── lektion32_kopfdaten_meilenstein ← Modulares Rechnungs-Parsing & Steuersatz/Betrags-Parsing
│
├── uebungen                           ← Eigene Übungsaufgaben & Lösungen
│
└── projekte                           ← Praxisanwendungen & Automatisierungen
    ├── Rechnungseingang               ← Hauptprojekt mit main.py, helpers.py, datenbank.py
    └── oracle
```

---

## 🛠️ Ausführung & Anwendung

```bash
# Hauptprogramm für Rechnungseingangs-Verarbeitung ausführen
python3 main.py
```

---

## 🤝 Lernmethode & Protokoll

Dieses Repository wird nach einem festen **1-zu-1-Lernprinzip** gepflegt:
- **Ein Thema nach dem anderen:** Fokus auf schrittweises Verstehen ohne Überforderung.
- **Direkte Dokumentation:** Abgeschlossene Lektionen werden unmittelbar ins Lernjournal und Nachschlagewerk überführt.
- **Praxisorientiert:** Jede Lektion schließt mit einer konkreten Übung ab.
