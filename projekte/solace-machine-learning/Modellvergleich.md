# Modellvergleich und Qualitätssicherung

[Zur Fallstudie](README.md) · [Testwerte](testwerte.csv) · [Kennzahlen nachrechnen](auswertung.py)

## Wartezeit · 90 Tagesmessungen

Ich habe die Zielgröße `wait_time` mit der Zahl geplanter Termine, der Personalbesetzung und dem Wochenendindikator modelliert. Zwei zusätzliche Messzeilen stimmen vollständig mit anderen Zeilen überein. Ohne Datum oder Tagesschlüssel lässt sich nicht entscheiden, ob sie doppelt gespeichert wurden. Deshalb habe ich sie beibehalten. Das kann die Unabhängigkeit der Messungen beeinträchtigen.

**Erklärung.** Die multiple lineare Regression auf allen 90 Beobachtungen ergab ein R² von 0,6672. Bei gleicher Terminzahl und gleichem Wochenendstatus war eine weitere Dienstkraft mit durchschnittlich 1,2765 Minuten kürzerer Wartezeit verbunden. Die Personaleinteilung könnte selbst von der erwarteten Belastung abhängen. Aus dem Koeffizienten folgt keine garantierte Wirkung einer zusätzlichen Schicht.

**Prognose.** Ich reservierte mit `random_state=42` zufällig 23 Tage für den Test. Die anderen 67 Tage dienten zum Vergleich in fünf Trainingsfaltungen. Die Baseline berechnet jeweils den Mittelwert nur aus dem Trainingsanteil. Der Random Forest verwendet 200 Bäume, Tiefe 4 und mindestens drei Beobachtungen pro Blatt.

| Modell | Mittlere MAE im Training mit Kreuzvalidierung | Test-MAE | Test-RMSE | Test-R² |
|---|---:|---:|---:|---:|
| Mittelwert | 2,7390 | 3,0568 | 3,6360 | −0,0003 |
| Lineare Regression | 1,4898 | 2,1614 | 2,5433 | 0,5106 |
| Random Forest | 2,0270 | 1,8816 | 2,2893 | 0,6034 |

MAE und RMSE stehen in Minuten. Die MAE gewichtet jeden absoluten Fehler gleich. Die RMSE reagiert stärker auf große Abweichungen. Die lineare Regression verbessert die Test-MAE gegenüber dem Mittelwert um 0,8954 Minuten. Der Random Forest schneidet auf den 23 Testtagen besser ab. Ein Wechsel nach Sichtung der Testergebnisse würde den Testsatz für die Modellauswahl verwenden. Deshalb blieb die vorher getroffene Auswahl bestehen.

## Terminausfälle · 400 Profile

54 der 400 Profile haben die Zielklasse `no_show = 1`. Ich prüfte Vollständigkeit, Wertebereiche und Kodierung und entfernte `true_segment` aus den Eingaben. Vor einem realen Einsatz müsste für jedes Merkmal geklärt sein, ob es zum Kontaktzeitpunkt schon vorliegt.

Ich teilte die Profile unter Erhalt der Klassenanteile in 300 Trainings- und 100 Testprofile auf. Imputation, Skalierung und Kodierung liefen innerhalb der Trainingsfaltungen. Alle Modelle nutzten dieselben fünf stratifizierten Faltungen.

| Modell | Mittlere Average Precision | Mittlere ROC-AUC |
|---|---:|---:|
| Mehrheitsklasse | 0,1367 | 0,5000 |
| Logistische Regression | 0,4711 | 0,7827 |
| Random Forest | 0,4139 | 0,7540 |

Bei seltenen Ausfällen wählte ich die Average Precision als Hauptkriterium. Sie fasst die Trefferqualität über unterschiedliche Recall-Stufen zusammen. Die logistische Regression lag vorn. Auf den zurückgehaltenen Daten sanken die Werte auf 0,2872 und 0,7294. Ein konstanter Score erreicht dort eine Average Precision von 0,13.

## Kontaktregel

Für jedes Trainingsprofil nutzte ich eine Vorhersage aus einer Faltung, in der dieses Profil nicht zum Anpassen des Modells verwendet wurde. Bei Schwelle 0,12 erreichte ich im Training 70,73 % Recall und 28,16 % Precision bei 103 Markierungen. Das Ziel von 70 % war eine Annahme für die Übung. Die unabhängige Testauswertung folgt hier.

| Regel | Richtig negativ | Fehlalarme | Übersehen | Erkannt | Recall | Precision | Accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|
| Immer erschienen | 87 | 0 | 13 | 0 | 0 % | undefiniert | 87 % |
| Schwelle 0,50 | 81 | 6 | 10 | 3 | 23,08 % | 33,33 % | 84 % |
| Schwelle 0,12 | 62 | 25 | 4 | 9 | 69,23 % | 26,47 % | 71 % |

**Nachrechnung.** Im Ordner dieser Datei berechnet `python auswertung.py` aus den vier Feldern jeder Zeile die Kennzahlen. Bei null Markierungen gibt es keinen Nenner für die Precision.

**Grenzen.** Ein zusätzlicher erkannter Fall verändert den Recall um 7,69 Prozentpunkte. Vor einem Einsatz würde ich spätere Zeiträume separat testen, Kalibrierung und Fehlerquoten nach Gruppen prüfen und die verfügbaren Kontaktplätze gegen den Aufwand abwägen. Die 34 Markierungen bezeichnen mögliche Kontakte. Wie viele Ausfälle eine Intervention verhindert, ist offen.
