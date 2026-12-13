""" Funktionen zur Extraktion von Rechnungsdetails aus PDF-Dateien """
#   =========================================
#   Erstellt von Axel Hörnschemeyer
#   Stand: 1.00
#   eMail: axel.hoernschemeyer@googlemail.com
#   =========================================

import helpers

def erkenne_rechnungsdetails(text_inhalt_pdf,aussteller):
    """ Ermittelt die Rechnungsdetails anhand des Textes auf der ersten Seite. """
    details = {}
    match aussteller:
        case "Drillisch Online GmbH":
            for index, zeile in enumerate(text_inhalt_pdf):
                if "Kunden Nr." in zeile:
                    details["Kunden-Nr."]       = text_inhalt_pdf[index + 1].strip()
                elif "Datum" in zeile:
                    details["Rechnungsdatum"]   = text_inhalt_pdf[index + 1].strip()
                elif "Rufnummer" in zeile:
                    details["Rufnummer"]        = text_inhalt_pdf[index + 1].strip()
                elif "Tarif" == zeile:
                    details["Tarif"]            = text_inhalt_pdf[index + 1].strip()
                elif "Rechnung" == zeile:
                    details["Rechnungsnummer"]  = text_inhalt_pdf[index + 1].strip()
                elif "USt-Satz" in zeile:
                    details["USt-Satz"]         = text_inhalt_pdf[index + 1].split(" ")[0]
                elif "in Höhe von" in zeile:
                    # 1. Rechten Teil nach "in Höhe von " greifen
                    rechter_teil = zeile.split("in Höhe von ")[1]
                    # 2. Am ersten Leerzeichen trennen und das erste Wort (Index 0) nehmen
                    betrag = rechter_teil.split(" ")[0]
                    details["Rechnungsbetrag"] = round(float(betrag.replace(',', '.')), 2)
                elif "Für den Zeitraum" in zeile:
                    # 1. Text nach "Für den Zeitraum " nehmen ("01.09.-30.09.2026 ...")
                    rechter_teil = zeile.split("Für den Zeitraum ")[1]
                    # 2. Am ersten Leerzeichen trennen, Index [0] nehmen und säubern
                    details["Zeitraum"] = rechter_teil.split(" ")[0].strip()
                elif "Summe " in zeile:
                    # .split() ohne Arg fasst alle Leerzeichen zusammen!
                    teile = zeile.split()
                    if len(teile) >= 2:
                        details["NettoRGbetrag"] = round(float(teile[1].replace(',', '.')), 2)
                        details["USt-Betrag"] = round(float(teile[3].replace(',', '.')), 2)
                elif zeile.startswith("Guten Tag "):
                    # Entfernt den Text "Guten Tag " und das Komma am Ende, für den Empfänger
                    details["Empfänger"] = zeile.replace("Guten Tag ", "").rstrip(",").strip()
        case "Vodafone GmbH":
            for index, zeile in enumerate(text_inhalt_pdf):
                # 1. Zeitraum & Rechnungsdatum aus "Ihre Rechnung für November 2026"
                if "Ihre Rechnung für " in zeile:
                    monat_jahr = zeile.split("Ihre Rechnung für ")[1].strip()
                    von_datum, bis_datum = helpers.monat_jahr_zu_zeitraum(monat_jahr)

                    #details["Rechnungsdatum"] = von_datum  # Erster des Monats
                    details["VonDatum"] = von_datum
                    details["BisDatum"] = bis_datum

                # 2. Kundennummer
                elif "Kundennummer" in zeile or "Kundennummer:" in zeile:
                    details["Kunden-Nr."] = zeile.split(" ")[-1].strip()

                # 3. Rechnungsnummer
                elif "Rechnungsnummer" in zeile:
                    details["Rechnungsnummer"] = zeile.split(" ")[-1].strip()

                # 4. Gesamtbetrag (z. B. "Zu zahlender Gesamtbetrag             56,97 €")
                elif "Rechnungsbetrag (netto," in zeile:
                    teile = zeile.split()
                    # teile[-2] greift zielsicher auf '56,97' zu (vor dem '€')
                    details["Rechnungsbetrag"] = teile[-2]

                # 5. Rechnungsdatum (z. B. "Datum 5. November 2026")
                elif "Datum" in zeile:
                    invoice_date = zeile.split("Datum")[-1].strip()
                    details["Rechnungsdatum"] = helpers.datum_aus_text(invoice_date)

                #6. Empfänger (z. B. "Herr Max Mustermann") ermitteln
                elif "Herr" in zeile:
                    # Springe in die nächste Zeile und nimm den Empfängertext
                    details["Empfänger"] = text_inhalt_pdf[index + 1].strip()

                #7. Ust.-Satz (z. B. "USt-Satz 19%")
                elif "MwSt. (" in zeile:
                    teile = zeile.split()
                    for idx, teil in enumerate(teile):
                        #1. Ust-Steuer extrahieren (z. B. "19%")
                        if "%" in teil:
                            details["USt-Satz"] = teil.replace("(" ,"").replace(")", "").replace("%", "").strip()
                        #2. Ust-Betrag extrahieren (Element direkt nach dem "=")
                        if "=" in teil and idx + 1 < len(teile):
                            details["USt-Betrag"] = teile[idx + 1].replace(",", ".").strip()

                #8. Tarif (z. B. "Paket Internet/Phone")
                # aktuell wird 1 1 Paket Internet/Phone erkannt. Das passt aber nicht zum Tarif in der Tabelle.
                elif "Vodafone CableMax 1000" in zeile:
                    details["Tarif"] = "Vodafone CableMax 1000"
                    print(f"Tarif extrahiert: {details['Tarif']}")

    return details
