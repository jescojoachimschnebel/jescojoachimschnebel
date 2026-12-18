# 09 · PeakFlow | Vertriebsanalyse und KPI-Validierung in Power BI

**[Vollständiges Projekt auf GitHub](https://github.com/jescojoachimschnebel/PeakFlow-Advanced-Power-BI)** · [DAX-Beispiele](https://github.com/jescojoachimschnebel/PeakFlow-Advanced-Power-BI/blob/main/Kennzahlen.md) · [Prüfprotokoll](https://github.com/jescojoachimschnebel/PeakFlow-Advanced-Power-BI/blob/main/Validierung.md)

**305 Bestellungen · 321.150 USD Umsatz · 530 verkaufte Artikel**  
Power Query · Datenmodellierung · DAX · Performance Analyzer

Wie prüfe ich, ob ein Dashboard nach einem Filterwechsel noch die richtige Frage beantwortet? Bei PeakFlow habe ich die Kennzahlen zuerst mit den Quelldaten abgeglichen und anschließend einzelne Filterkombinationen getestet.

## Vom Auftrag zur Kennzahl

Aus 320 Quellzeilen blieben nach der Bereinigung 305 Bestellungen. Produkt, Kunde und Datum filtern die Bestelltabelle über aktive 1:n-Beziehungen. Ich berechne den Umsatz je Position aus Menge und Stückpreis. Für den durchschnittlichen Bestellwert zähle ich jede Bestellnummer einmal.

| Kontrolle | Ergebnis |
|---|---:|
| Europa | 156.896 USD |
| Nordamerika | 164.254 USD |
| Summe beider Regionen | 321.150 USD |
| Durchschnitt je Bestellung | 1.052,95 USD |

## Warum der Nenner zählt

Fahrräder machen weltweit 58,91 % des Umsatzes aus. In Europa sind es 61,18 %. Um den europäischen Anteil zu ermitteln, entferne ich im Nenner den Kategoriefilter und behalte die Region bei. Eine zusätzliche Auswahl einer einzelnen Artikelnummer bleibt wirksam. Wer beide Filter entfernt, misst den Beitrag zum weltweiten Umsatz.

Ein zweiter Test betrifft den Vergleich mit Nordamerika. Bei ausgewähltem Europa liefert das Ersetzen des Regionsfilters 164.254 USD. Mit `KEEPFILTERS` bleibt die Schnittmenge leer. Damit lässt sich ein leerer Vergleichswert von einem tatsächlichen Nullumsatz unterscheiden.

## Entscheidung zum Bericht

Ohne die Kategorietabelle sank der Median der gemessenen Laufzeit um 8 ms. Die Laufzeiten beider Varianten überschnitten sich bei jeweils drei Messungen deutlich. Ich habe die Detailansicht im Bericht belassen.

[Zur Projektübersicht](../../README.md) · [Separate PeakFlow-Analyse in Google Sheets](https://github.com/jescojoachimschnebel/PeakFlow-Umsatzanalyse-Q1-2025)
