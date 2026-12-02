"""Te same reguły bez formularza: adres z parametrami GET."""
import time
from urllib.parse import urlencode

import pytest

from kalkulator import Kalkulator
from konfiguracja import SKLEPTO_URL
from tablica import IDS, NAZWY, TABLICA


def adres(wartosc, karta=False, kod="", dostawa="kurier"):
    # TODO (krok E1): słownik parametrów, urlencode, pełny adres
    raise NotImplementedError("krok E1")

# TODO (krok E2): test_regula_get – tablica przez driver.get(adres(...))
# TODO (krok E3–E4): test_porownanie_czasu
