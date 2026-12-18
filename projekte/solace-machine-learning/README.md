# Solace Health Clinics | Machine Learning mit Python

**Wartezeiten schätzen und Terminausfälle erkennen**  
Python · Regression · Random Forest · Klassifikation · Modellvalidierung

Für die Klinikplanung sind zwei Fragen entscheidend. Wie genau lässt sich die Wartezeit schätzen? Wie viele zusätzliche Kontakte entstehen, wenn das Team mehr mögliche Terminausfälle erkennen möchte?

## Wartezeit in Minuten

Nach dem Modellvergleich per Kreuzvalidierung auf den Trainingsdaten habe ich die lineare Regression auf zurückgehaltenen Daten bewertet. Der mittlere absolute Fehler lag bei **2,16 Minuten**. Der RMSE lag bei **2,54 Minuten** und gewichtet größere Abweichungen stärker.

## Terminausfälle und Kontaktaufwand

Die logistische Regression gibt pro Termin einen Risikowert aus. Für 100 Testprofile mit 13 tatsächlichen Ausfällen habe ich zwei Schwellen verglichen.

| Schwelle | Markierte Termine | Erkannte Ausfälle | Fehlalarme | Übersehene Ausfälle |
|---|---:|---:|---:|---:|
| 0,50 | 9 | 3 | 6 | 10 |
| 0,12 | 34 | 9 | 25 | 4 |

Mit der niedrigeren Schwelle würde das Team 25 weitere Personen kontaktieren. Es erkennt sechs zusätzliche Ausfälle und erhält 19 weitere Fehlalarme. Der Anteil erkannter Ausfälle liegt bei 69,23 % und verfehlt das Trainingsziel von 70 % knapp.

## Was folgt für die Praxis?

Vor einem Einsatz würde ich Kontaktkapazität und Kosten festlegen und das Modell an späteren Terminen erneut prüfen. Bei nur 13 Ausfällen im Test verändert ein einziger Fall den Anteil erkannter Ausfälle um rund 7,7 Prozentpunkte. Ob eine Erinnerung einen Ausfall verhindert, bleibt eine eigene experimentelle Frage.

[Zur Projektübersicht](../../README.md) · [Separate Fallstudie zur Planung eines SMS-A/B-Tests](https://github.com/jescojoachimschnebel/solace-health-statistics-portfolio)
