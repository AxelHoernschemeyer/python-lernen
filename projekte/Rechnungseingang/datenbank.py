""" Datenbankanbindung aufbauen und abfragen ausführen. """
#   =========================================
#   Erstellt von Axel Hörnschemeyer
#   Stand: 1.00
#   eMail: axel.hoernschemeyer@googlemail.com
#   =========================================

import config
import oracledb

def get_all_vendor():
    """ Namen der Kreditoren auslesen und zurückgeben. """
    verbindung = oracledb.connect(
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        dsn=config.DSN
        )
    cursor = verbindung.cursor()
    # Abfrage
    cursor.execute("SELECT NAME FROM KREDITOREN")
    daten = cursor.fetchall()
    laenge = len(daten)
    vendor = []
    for zeile in range(laenge):
        vendor.append(daten[zeile][0])
    cursor.close()
    verbindung.close()
    return vendor

def get_vendor_id(vendor_name):
    """ ID des Kreditoren auslesen und zurückgeben. """
    verbindung = oracledb.connect(
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        dsn=config.DSN
        )
    cursor = verbindung.cursor()
    # Abfrage der Kreditoren-ID basierend auf dem Namen
    cursor.execute("SELECT ID FROM KREDITOREN WHERE NAME = :1", (vendor_name,))
    daten = cursor.fetchone()
    vendor_id = daten[0] if daten else None
    cursor.close()
    verbindung.close()
    return vendor_id

def get_tarif_id(tarif_name):
    """ ID des Tarifs auslesen und zurückgeben. """
    verbindung = oracledb.connect(
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        dsn=config.DSN
        )
    cursor = verbindung.cursor()
    # Abfrage der Tarif-ID basierend auf dem Namen
    cursor.execute("SELECT ID FROM TARIFE WHERE BEZEICHNUNG = :1", (tarif_name,))
    daten = cursor.fetchone()
    tarif_id = daten[0] if daten else None
    cursor.close()
    verbindung.close()
    return tarif_id

def rechnung_existiert(rg_nummer, kreditor_id):
    """Prüft ob die Rechnung mit Rechnungsnummer und Kreditor-ID schon existiert."""
    sql = "SELECT COUNT(*) FROM RECHNUNGS_KOPF WHERE RG_NUMMER = :1 AND KREDITOR_ID = :2"
    print(f"Prüfe, ob Rechnung {rg_nummer} für Kreditor-ID {kreditor_id} bereits existiert...")

    con = None
    cursor = None
    anzahl = 0
    try:
        con = oracledb.connect(user=config.DB_USER, password=config.DB_PASSWORD, dsn=config.DSN)
        cursor = con.cursor()
        cursor.execute(sql, (rg_nummer, kreditor_id))

        # fetchone() [0] holt die reine Trefferanzahl (0 oder +1)
        anzahl = cursor.fetchone() [0]

    except oracledb.Error as e:
        print(f"Fehler beim Prüfen der Rechnung: {e}")

    finally:
        # Wird immer ausgeführt, egal ob ein Fehler aufgetreten ist oder nicht
        if cursor:
            cursor.close()
        if con:
            con.close()

    return anzahl > 0

def speichere_rechnung(kreditor_id, tarif_id, file_name, details):
    """ Rechnung in der Datenbank speichern."""

    # 1. Variablen vorab einstellen.
    verbindung = None
    cursor = None

    try:
        verbindung = oracledb.connect(
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            dsn=config.DSN
            )
        cursor = verbindung.cursor()

        # 1. Erst prüfen, ob VonDatum und BisDatum bereits einzeln im Dictionary
        # liegen (z.B. bei Vodafone-Rechnungen)
        von_datum = details.get("VonDatum", "")
        bis_datum = details.get("BisDatum", "")

        # 2. Falls nicht, zerlegen wir das Feld "Zeitraum"
        # (z.B. bei Drillisch: "01.09. - 30.09.2026")
        if not von_datum and "Zeitraum" in details:
            zeitraum_str = details.get("Zeitraum", "")
            if "-" in zeitraum_str:
                von_teil, bis_teil = zeitraum_str.split("-")
                bis_datum = bis_teil.strip()  # z.B. "30.09.2026"
                von_teil = von_teil.strip()  # z.B. "01.09.2026"

                # Jahr aus dem Enddatum ("30.09.2026") holen -> "2026".
                jahr = bis_datum.split(".")[-1]

                # Wir prüfen mit len(von_teil.split(".")) , wie viele Teile
                # durch Punkte getrennt sind:
                # "01.09." -> 2 Teile (Tag und Monat) -> Jahr fehlt, anhängen!
                # "01.09.2026" -> 3 Teile (Tag + Monat + Jahr) -> Jahr ist schon da!
                if len(von_teil.split(".")) == 2:
                    von_datum = f"{von_teil}.{jahr}"
                else:
                    von_datum = von_teil

        # 3. Beträge und Steuersätze sauber in Zahlen (float) umwandeln
        ust_satz = float(details.get("USt-Satz", "0").replace(",", "."))
        # Nettobetrag holen (sucht erst nach "NettoRGbetrag", sonst nach "Rechnungsbetrag"):
        betrag_netto_str = details.get("NettoRGbetrag", details.get("Rechnungsbetrag", "0"))
        betrag_netto = float(betrag_netto_str.replace(",", "."))

        # USt-Betrag in Zahl umwandeln (wichtig für die Oracle Number-Spalte!):
        ust_betrag = float(details.get("USt-Betrag", "0").replace(",", "."))

        # Bruttobetrag berechnen:
        betrag_brutto = betrag_netto + (betrag_netto * ust_satz / 100)

        # Datenreihenfolge, wie sie in den Details stehen:
        #   0: Kunden-Nr.,
        #   1: Rechnungsdatum,
        #   2: Rufnummer,
        #   3: Tarif,
        #   4: Rechnungsnummer,
        #   5: USt-Satz,
        #   6: Rechnungsbetrag
        #   7: Zeitraum
        #   8: Nettorechnungsbetrag
        #   9: Bruttobetrag
        #   10: Ust-Betrag
        sql = """
            INSERT INTO RECHNUNGS_KOPF (KREDITOR_ID, KUNDEN_NUMMER, RG_DATUM, RUFNUMMER, TARIF_ID, RG_NUMMER, UST_SATZ, RG_ZEITRAUM_VON, RG_ZEITRAUM_BIS, DATEINAME_IMP, BETRAG_NETTO,BETRAG_BRUTTO,UST_BETRAG,KUNDENNAME)
            VALUES (:1, :2, TO_DATE(:3, 'DD.MM.YYYY'), :4, :5, :6, :7, TO_DATE(:8, 'DD.MM.YYYY'), TO_DATE(:9, 'DD.MM.YYYY'), :10, :11, :12, :13, :14)
        """

        cursor.execute(sql, (
            kreditor_id,
            details.get("Kunden-Nr.", ""),
            details.get("Rechnungsdatum", ""),
            details.get("Rufnummer", ""),
            tarif_id,
            details.get("Rechnungsnummer", ""),
            ust_satz,
            von_datum,
            bis_datum,
            file_name,
            betrag_netto,
            betrag_brutto,
            ust_betrag,
            details.get("Empfänger", details.get("Kundenname", ""))
        ))

        verbindung.commit()
        print("✅ Rechnung erfolgreich in Oracle gespeichert!")

    except oracledb.Error as e:
        print(f"❌ Fehler beim Speichern der Rechnung: {e}")

    finally:
        # Wird immer ausgeführt, egal ob ein Fehler aufgetreten ist oder nicht
        if cursor:
            cursor.close()
        if verbindung:
            verbindung.close()
