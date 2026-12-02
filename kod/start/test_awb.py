"""AWB: próg darmowej dostawy (200,00 zł) i zakres wartości R-4."""
import pytest

# TODO (krok C5): dokładny tekst komunikatu błędu ze strony
KOMUNIKAT = ""

# TODO (krok C2): test_prog_darmowej_dostawy – 199.99, 200.00, 200.01
#                 oraz te same wartości z przecinkiem
# TODO (krok C4): test_zakres_poprawny – 0.01, 10000.00
# TODO (krok C4): test_zakres_niepoprawny – 0.00, 10000.01, -5, abc,
#                 pusty tekst, 12.345
