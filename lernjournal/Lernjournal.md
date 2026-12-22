# 🐍 Python Lernjournal

> **Repository:** `python-lernen`  
> **Ziel:** Python von Grund auf lernen und sicher für Automatisierungen, Datenverarbeitung & Datenbankanbindungen anwenden.

---

## 📌 Inhaltsverzeichnis

- [Überblick & Ziele](#überblick--ziele)
- [Lektionen 01–25 (Rückblick)](#lektionen-0125-rückblick)
- [Lektion 26 – Batch-Verarbeitung von PDF-Rechnungen mit `pathlib` & `shutil`](#lektion-26--batch-verarbeitung-von-pdf-rechnungen-mit-pathlib--shutil)
- [Lektion 27 – Fehlerabfangung & Dokumententyp-Filterung bei Batch-Imports](#lektion-27--fehlerabfangung--dokumententyp-filterung-bei-batch-imports)
- [Lektion 28 – Duplikatsprüfung & Stummschalten von `pypdf`-Loggerwarnungen](#lektion-28--duplikatsprüfung--stummschalten-von-pypdf-loggerwarnungen)
- [Lektion 29 – Modul `helpers.py`, DRY-Prinzip, Datums-Konvertierung & `calendar.monthrange`](#lektion-29--modul-helperspy-dry-prinzip-datums-konvertierung--calendarmonthrange)
- [Lektion 30 – Unpacking-Fix, Refactoring von `datenbank.py` & Behebung der Duplikatsprüfung](#lektion-30--unpacking-fix-refactoring-von-datenbankpy--behebung-der-duplikatsprüfung)
- [Lektion 31 – Systematische Feld-Verifikation & Robustes String-Parsing für Steuersätze](#lektion-31--systematische-feld-verifikation--robustes-string-parsing-für-steuersätze)
- [Lektion 32 – `UST_BETRAG`, `enumerate`-Scopes & Abschluss aller Kopfdaten für `RECHNUNGS_KOPF`](#lektion-32--ust_betrag-enumerate-scopes--abschluss-aller-kopfdaten-für-rechnungs_kopf)
- [📊 Zusammenfassung & Aktueller Lernstand](#-zusammenfassung--aktueller-lernstand)
- [🎯 Nächste Meilensteine](#-nächste-meilensteine)

---

## Überblick & Ziele

### 🚀 Langfristige Schwerpunkte
- Python-Grundlagen (Variablen, Bedingungen, Schleifen, Listen)
- Datentypen & Datenstrukturen
- Funktionen, Module & Dateiverarbeitung (`open()`, `read()`, `write()`)
- Fehlerbehandlung (`try` / `except`)
- Objektorientierte Programmierung (OOP)
- Automatisierung, PDF-Auswertungen & Datenbankanbindungen (Oracle)

### 🛠️ Praxisprojekte
- PDF-Rechnungen automatisiert auswerten & stapelverarbeiten
- Daten validieren, Fehler protokollieren & Duplikate abfangen
- Datenbanken anbinden & Importprozesse steuern

---

## Lektionen 01–25 (Rückblick)

*(Alle Lektionen 01 bis 25 wurden erfolgreich absolviert und im Nachschlagewerk sowie den vorigen Lernjournalen vollständig dokumentiert.)*

---

## Lektion 26 – Batch-Verarbeitung von PDF-Rechnungen mit `pathlib` & `shutil`

*(In Lektion 26 wurde die Stapelverarbeitung mit pathlib und shutil erfolgreich umgesetzt.)*

---

## Lektion 27 – Fehlerabfangung & Dokumententyp-Filterung bei Batch-Imports

*(In Lektion 27 wurde die Dokumententyp-Filterung für `_egn.pdf` eingebaut.)*

---

## Lektion 28 – Duplikatsprüfung & Stummschalten von `pypdf`-Loggerwarnungen

*(In Lektion 28 wurde die Duplikatsprüfung konzipiert und Logger-Warnungen stummgeschaltet.)*

---

## Lektion 29 – Modul `helpers.py`, DRY-Prinzip, Datums-Konvertierung & `calendar.monthrange`

*(In Lektion 29 wurde das Hilfsmodul `helpers.py` erstellt.)*

---

## Lektion 30 – Unpacking-Fix, Refactoring von `datenbank.py` & Behebung der Duplikatsprüfung

*(In Lektion 30 wurde das DB-Refactoring durchgeführt und die Duplikatsprüfung korrigiert.)*

---

## Lektion 31 – Systematische Feld-Verifikation & Robustes String-Parsing für Steuersätze

*(In Lektion 31 wurden `RG_NUMMER`, `KUNDEN_NUMMER`, `KUNDENNAME` und `UST_SATZ` verifiziert.)*

---

## Lektion 32 – `UST_BETRAG`, `enumerate`-Scopes & Abschluss aller Kopfdaten für `RECHNUNGS_KOPF`

### 📚 Gelernt
- **Korrektur der Schleifensteuerung:** Entfernen des zu frühen `break` nach `%` in `elif "MwSt. (" in zeile:`, sodass die Schleife auch nachfolgende Tokens wie `=` durchläuft.
- **Wortgenaue Index-Zugriffe mit `enumerate()`:** Nutzung von `for idx, teil in enumerate(teile)` mit Absicherung `idx + 1 < len(teile)`, um bei Treffer auf `=` das direkt darauffolgende Wort (den Steuerbetrag) auszulesen und Kommas in Punkte umzuwandeln (`.replace(",", ".")`).
- **Verständnis von `enumerate()`-Scopes:**
  - **Zeilenebene (`index`):** `enumerate(text_inhalt_pdf)` zählt die Zeilen des gesamten PDF-Dokuments.
  - **Wortebene (`idx`):** `enumerate(zeile.split())` zählt die Wörter innerhalb einer einzelnen Textzeile.
- **Handling von optionalen Datenbankfeldern (`Nullable`):**
  - Spalten wie `RUFNUMMER` und `TARIF_ID` sind in Oracle als `Nullable` definiert und dürfen `None` / `NULL` sein.
  - `RUFNUMMER` kann leer bleiben oder bei Bedarf auf `Vertragsnummer` als Fallback zugreifen.
  - `TARIF_ID`: Auslesen des Haupttarifs `"Vodafone CableMax 1000"` und Aufrufen von `datenbank.get_tarif_id()`.

### 💻 Code-Lösung (`get_invoice_details.py` - USt-Betrag & Tarif-ID)
```python
# USt.-Satz & USt.-Betrag (z. B. "Enthaltene MwSt. (19%) = 1,59 €")
elif "MwSt. (" in zeile:
    teile = zeile.split()
    for idx, teil in enumerate(teile):
        if "%" in teil:
            details["USt-Satz"] = teil.replace("(", "").replace(")", "").replace("%", "").strip()
        if "=" in teil and idx + 1 < len(teile):
            details["USt-Betrag"] = teile[idx + 1].replace(",", ".").strip()

# Tarif-ID auflösen
tarif_bezeichnung = details.get("Tarif")
if tarif_bezeichnung:
    tarif_id = db.get_tarif_id(tarif_bezeichnung, PWD)
else:
    tarif_id = None
```

### 🎯 Status
✅ **Meilenstein erreicht!** Alle 8 Felder der Tabelle `RECHNUNGS_KOPF` sind vollständig ausgelesen, verifiziert und abgesichert.

---

## 📊 Zusammenfassung & Aktueller Lernstand

| Thema / Konzept | Status |
| :--- | :---: |
| Modulares Rechnungs-Parsing & Oracle `INSERT` | ✅ |
| **Lektion 26: Batch-Verarbeitung mit `pathlib` & `shutil`** | ✅ |
| **Lektion 27: Fehlerabfangung & Dokumententyp-Filterung (`_egn.pdf`)** | ✅ |
| **Lektion 28: Duplikatsprüfung (`SELECT COUNT(*)`) & `pypdf`-Logging** | ✅ |
| **Lektion 29: Hilfsmodul `helpers.py`, Monats-Parsing & `calendar.monthrange`** | ✅ |
| **Lektion 30: Unpacking-Fix, DB-Refactoring (`finally`) & Duplikatsprüfung** | ✅ |
| **Lektion 31: Systematische Feld-Verifikation (`UST_SATZ`)** | ✅ |
| **Lektion 32: `UST_BETRAG`, Scopes & 100% Fertigstellung `RECHNUNGS_KOPF`** | ✅ |

---

## 🎯 Nächste Meilensteine

- 🔜 **Einzelverbindungsnachweise parsen (`RECHNUNGS_ZEILEN`):** Auslesen der EGN-PDFs (`..._egn.pdf`) und Schreiben der Einzelpositionen in `RECHNUNGS_ZEILEN`.
