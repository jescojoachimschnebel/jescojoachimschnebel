# 10 · Solace Health Clinics | Machine Learning und KI

**Jesco-Joachim Schnebel · Python · Regression · Klassifikation · Modellvalidierung**

Im Klinikbetrieb konkurrieren zwei Ziele. Das Team möchte möglichst viele Ausfälle früh erkennen und zugleich unnötige Kontakte vermeiden. Ich habe untersucht, wie die Entscheidungsschwelle diesen Zielkonflikt verändert. In einer zweiten Analyse habe ich die Wartezeit aus Tagesdaten geschätzt.

![Bei Schwelle 0,50 sind neun Kontakte vorgesehen, bei 0,12 sind es 34.](kontakte.svg)

[Modellvergleich und Methodik](Modellvergleich.md) · [Aggregierte Testwerte](testwerte.csv) · [Python-Auswertung](auswertung.py)

## Drei Datenbestände, drei Fragen

| Auswertung | Beobachtungseinheit | Ergebnis |
|---|---|---|
| Ausfallwahrscheinlichkeit | 360 vereinbarte Termine | 52 Ausfälle, entsprechend 14,44 % |
| Wartezeit | 90 Tagesmessungen | Mittlerer absoluter Fehler der ausgewählten Regression auf 23 Testtagen von 2,16 Minuten |
| Klassifikation | 400 Profile, davon 100 im Test | 9 von 13 Ausfällen erkannt, 25 Fehlalarme bei Schwelle 0,12 |

Die 360 Termine und 400 Profile sind getrennte Auswertungen. Ihre Ausfallquoten haben unterschiedliche Bezugsgrößen.

## 1 · Wie groß ist das Ausgangsrisiko?

Ich prüfte die Kodierung der Termine und berechnete den Anteil ausgefallener Termine innerhalb jeder Besuchsart. Bei Erstbesuchen fielen 47 von 173 Terminen aus (27,17 %), bei Folgebesuchen 5 von 187 (2,67 %). Die Differenz von rund 24,5 Prozentpunkten ist ein Anlass, den Ablauf vor dem ersten Termin zu untersuchen. Sie erklärt die Ursachen noch nicht.

## 2 · Wie genau lässt sich die Wartezeit vorhersagen?

Ich verglich eine Mittelwertprognose, lineare Regression und Random Forest. Die lineare Regression hatte im Trainingsvergleich die kleinste mittlere absolute Abweichung. Auf den Testdaten fiel der Fehler beim Random Forest geringer aus. Ich dokumentiere beide Ergebnisse und halte an der Auswahlregel fest. Der [Methodenbericht](Modellvergleich.md) zeigt sämtliche Vergleichswerte und den Unterschied zwischen Modellanpassung und Prognose.

## 3 · Welche Termine sollte das Team prüfen?

| Schwelle | Markierungen | Erkannte Ausfälle | Fehlalarme | Übersehene Ausfälle |
|---|---:|---:|---:|---:|
| 0,50 | 9 | 3 | 6 | 10 |
| 0,12 | 34 | 9 | 25 | 4 |

Für sechs zusätzlich erkannte Ausfälle müsste das Team 25 weitere Termine prüfen. 19 dieser zusätzlichen Markierungen wären Fehlalarme. Das Ziel von 70 % erkannten Ausfällen wurde im Test mit 69,23 % knapp verfehlt. Eine Regel, die immer Anwesenheit vorhersagt, wäre bei 87 % der Profile korrekt und würde sämtliche Ausfälle übersehen.

## Arbeit mit KI und Prüfung der Ergebnisse

Im Prüfungsnotebook habe ich für die KI-gestützten Aufgaben die Fragestellung, Eingaben, Prüfregeln und erwarteten Ausgaben festgehalten. Ich prüfte unter anderem die Trennung von Training und Test, verglich die Modelle mit einfachen Referenzwerten und übersetzte die Fehlermatrix in konkrete Kontaktzahlen.

Die hier veröffentlichte Nachrechnung verwendet ausschließlich zusammengefasste Ergebnisse des Prüfungsnotebooks. Sie reproduziert die Klassifikationskennzahlen ohne personenbezogene Einzeldaten. Das vollständige Modelltraining benötigt die ursprünglichen Kursdaten.

[Projekt 07 · Statistik und SMS-Versuchsplanung](https://github.com/jescojoachimschnebel/solace-health-statistics-portfolio) · [Zum Portfolio](../../README.md)
