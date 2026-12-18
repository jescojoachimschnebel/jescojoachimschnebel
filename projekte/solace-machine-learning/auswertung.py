"""Berechnet die Testmetriken aus den aggregierten Ergebnissen. Kein Modelltraining."""
import csv
from pathlib import Path

def rate(numerator, denominator):
    return f"{numerator/denominator:.2%}" if denominator else "nicht definiert"

with Path(__file__).with_name("testwerte.csv").open(encoding="utf-8") as file:
    for row in csv.DictReader(file):
        tn, fp, fn, tp = [int(row[k]) for k in ("tn", "fp", "fn", "tp")]
        n = tn + fp + fn + tp
        assert n == 100 and fn + tp == 13
        print(row["modell"], row["schwelle"], "Kontakte", tp + fp,
              "Recall", rate(tp, tp + fn), "Precision", rate(tp, tp + fp),
              "Accuracy", rate(tp + tn, n))
