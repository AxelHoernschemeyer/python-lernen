# 🐍 Python Nachschlagewerk

> **Persönliches Nachschlagewerk für die Python-Ausbildung**  
> *Ziel:* Python verstehen, anwenden und eigene Programme entwickeln.

---

## 📌 Inhaltsverzeichnis

- [1. Variablen](#1-variablen)
- [2. Datentypen & Typprüfung](#2-datentypen--typprüfung)
- [3. Rechenoperatoren](#3-rechenoperatoren)
- [4. Datentyp-Umwandlung & String-Operationen](#4-datentyp-umwandlung--string-operationen)
- [5. Ein- und Ausgaben](#5-ein--und-ausgaben)
- [6. Bedingungen & Logische Operatoren](#6-bedingungen--logische-operatoren)
- [7. Schleifen (`while` & `for`)](#7-schleifen-while--for)
- [8. Listen](#8-listen)
- [9. Schleifen mit Listen](#9-schleifen-mit-listen)
- [10. Nützliche Listenfunktionen](#10-nützliche-listenfunktionen)
- [11. Verschachtelte Schleifen](#11-verschachtelte-schleifen)
- [12. Eigene Funktionen (`def`), Parameter & Mehrfach-Rückgabe](#12-eigene-funktionen-def-parameter--mehrfach-rückgabe)
- [13. Dateizugriffe (`open()`) & Text-Parsing](#13-dateizugriffe-open--text-parsing)
- [14. Fehlerbehandlung (`try / except`)](#14-fehlerbehandlung-try--except)
- [15. Oracle-Datenbankanbindung (`oracledb`)](#15-oracle-datenbankanbindung-oracledb)
- [16. Robuster Datei-Import mit Fehler-Logging](#16-robuster-datei-import-mit-fehler-logging)
- [17. Oracle-Metadaten & Beispieldaten auslesen](#17-oracle-metadaten--beispieldaten-auslesen)
- [18. PDF-Parsing mit `pypdf`, `strip()` / `split()` & Text-Extraction](#18-pdf-parsing-mit-pypdf-strip--split--text-extraction)
- [19. Moderne Pfadverwaltung mit `pathlib` & Projektstruktur](#19-moderne-pfadverwaltung-mit-pathlib--projektstruktur)
- [20. Nützliche Befehle & Ausblick](#20-nützliche-befehle--ausblick)
- [21. Modulare Software-Architektur & `match/case`-Parsing](#21-modulare-software-architektur--matchcase-parsing)
- [22. Python-Interna & `__pycache__` (Bytecode-Cache)](#22-python-interna--pycache-bytecode-cache)
- [23. Oracle-Import (`RECHNUNGS_KOPF`), Stammdaten-IDs & `shutil`-Archivierung](#23-oracle-import-rechnungs_kopf-stammdaten-ids--shutil-archivierung)
- [24. Batch-Verarbeitung mit `pathlib`, `pypdf`-Logging & Dokument-Filterung](#24-batch-verarbeitung-mit-pathlib-pypdf-logging--dokument-filterung)
- [25. Universelles Hilfsmodul (`helpers.py`), DRY-Prinzip & Datums-Konvertierung](#25-universelles-hilfsmodul-helperspy-dry-prinzip--datums-konvertierung)
- [26. Oracle-Duplikatsprüfung vor dem `INSERT`](#26-oracle-duplikatsprüfung-vor-dem-insert)
- [27. Tupel-Rückgabe (Unpacking), `finally`-Ressourcen-Cleanup & Robuste Typ-Konvertierung](#27-tupel-rückgabe-unpacking-finally-ressourcen-cleanup--robuste-typ-konvertierung)
- [28. Robustes String-Parsing von variablen Textzeilen (Gegen `IndexError`)](#28-robustes-string-parsing-von-variablen-textzeilen-gegen-indexerror)
- [29. Token-Iteration mit `enumerate()`, Index-Absicherung & Scope-Unterscheidung](#29-token-iteration-mit-enumerate-index-absicherung--scope-unterscheidung)

---

## 1. Variablen

Variables store values in memory. In Python, no explicit declaration is required—Python determines the data type automatically based on the assigned value.

```python
name = "Axel"
alter = 54

print(name, alter)
print("Mein Name:", name, "Mein Alter:", alter)
```

> 💡 **Merksatz:**  
> `Variable = Name für einen gespeicherten Wert im Arbeitsspeicher`

---

## 2. Datentypen & Typprüfung

### Die wichtigsten Grunddatentypen

| Datentyp | Kurzzeichen | Bedeutung | Beispiel |
| :--- | :--- | :--- | :--- |
| **String** | `str` | Text | `"Axel"` |
| **Integer** | `int` | Ganze Zahl | `54` |
| **Float** | `float` | Gleitkommazahl | `1.82` |
| **Boolean** | `bool` | Wahrheitswert | `True` / `False` |

---

## 27. Tupel-Rückgabe (Unpacking), `finally`-Ressourcen-Cleanup & Robuste Typ-Konvertierung

### 1. Tupel-Rückgabe vs. String-Formatierung
Bei Funktionen, deren Rückgabe entpackt werden soll (`a, b = funktion()`), muss explizit ein **Tupel** mittels Komma zurückgegeben werden.

```python
# ✅ Richtig: Gibt ein Tupel aus zwei Elementen zurück
return von_datum, bis_datum
```

---

## 28. Robustes String-Parsing von variablen Textzeilen (Gegen `IndexError`)

Beim Parsen von unstrukturiertem PDF-Text neigen feste negative Indizes (wie `teile[-6]`) zu `IndexError: list index out of range`, wenn eine Zeile weniger Wörter enthält als angenommen.

### Schleife über Zeilen-Tokens (Variante A)
Anstatt sich auf fixe Wortpositionen zu verlassen, zerlegt man die Zeile mit `.split()` und sucht gezielt nach charakteristischen Zeichen (z. B. `%` für Steuersätze):

```python
elif "MwSt. (" in zeile:
    teile = zeile.split()
    for teil in teile:
        if "%" in teil:
            # Säubert Sonderzeichen ab: "(19%)" -> "19"
            ust_satz = teil.replace("(", "").replace(")", "").replace("%", "").strip()
            break
```

> 💡 **Merksätze:**  
> - Feste Indizes (`[-6]`) vermeiden, da PDF-Zeilenlängen variieren.  
> - Token-Iteration mit `.split()` und Mustersuche (`if "%" in teil`) schützt vor `IndexError`.

---

## 29. Token-Iteration mit `enumerate()`, Index-Absicherung & Scope-Unterscheidung

### 1. Nachbarelemente sicher auslesen mit `enumerate()`
Um nach einem bestimmten Symbol (wie `=`) das direkt darauffolgende Wort abzugreifen, nutzt man `enumerate()`.
Durch die Bedingung `idx + 1 < len(teile)` stellt man sicher, dass keine `IndexError`-Exceptions geworfen werden, falls das Symbol am Zeilenende steht.

```python
elif "MwSt. (" in zeile:
    teile = zeile.split()
    for idx, teil in enumerate(teile):
        if "%" in teil:
            details["USt-Satz"] = teil.replace("(", "").replace(")", "").replace("%", "").strip()
        
        # Greift sicher das Element direkt NACH dem '=' ab:
        if "=" in teil and idx + 1 < len(teile):
            details["USt-Betrag"] = teile[idx + 1].replace(",", ".").strip()
```

### 2. Scope-Unterscheidung bei `enumerate()`
- **Äußerer Scope:** `for index, zeile in enumerate(text_inhalt_pdf):` $\rightarrow$ `index` zählt **Zeilen im Gesamtdokument**.
- **Innerer Scope:** `for idx, teil in enumerate(zeile.split()):` $\rightarrow$ `idx` zählt **Wörter in dieser einzelnen Zeile**.

> 💡 **Merksätze:**  
> - Kein verfrühtes `break` in Schleifen setzen, wenn noch nachfolgende Bedingungen in derselben Zeile geprüft werden müssen.  
> - Nachbar-Indizes immer mit `idx + 1 < len(liste)` absichern.  
> - Zeilen-Index (`index`) und Wort-Index (`idx`) niemals verwechseln!

