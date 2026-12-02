"""Pełna tablica decyzyjna kalkulatora (reguły R-1 i R-2).

Warunki: W1 karta stałego klienta, W2 wartość >= 200,00 zł,
W3 poprawny kod STUDENT10. Dostawa zawsze: kurier (15,00 zł).
"""
KOD = "STUDENT10"

TABLICA = [
    # wartość  karta  kod   rabat  dostawa  do zapłaty
    ("250.00", True,  KOD, "15%", "0.00",  "212.50"),  # R1 T T T
    # TODO (krok B4): reguły R2–R8 z Twojej tablicy decyzyjnej
]
NAZWY = "wartosc, karta, kod, rabat, dostawa, zaplata"
IDS = [f"R{i}" for i in range(1, len(TABLICA) + 1)]
