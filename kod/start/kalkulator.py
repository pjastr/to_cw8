"""Klasa pomocnicza do obsługi strony kalkulator.php (SklepTO)."""
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from konfiguracja import SKLEPTO_URL


class Kalkulator:
    def __init__(self, driver):
        self.driver = driver
        # w trakcie przeładowania strony Chrome potrafi zgłosić
        # ogólny WebDriverException zamiast "stale element"
        self.wait = WebDriverWait(
            driver, 5, ignored_exceptions=[WebDriverException])

    def otworz(self):
        self.driver.get(f"{SKLEPTO_URL}/kalkulator.php")
        return self

    def wypelnij(self, wartosc, karta=False, kod="",
                 dostawa="kurier"):
        # TODO (krok B3): pole #wartosc (clear + send_keys),
        # checkbox #karta (kliknij tylko, gdy stan jest inny),
        # pole #kod, radio #dostawa-<dostawa>
        raise NotImplementedError("krok B3")

    def oblicz(self):
        # TODO (krok B3): kliknij #oblicz i poczekaj na nową stronę
        # (EC.staleness_of)
        raise NotImplementedError("krok B3")

    def tekst(self, id_elementu):
        return self.driver.find_element(By.ID, id_elementu).text

    def wynik(self):
        """(rabat, koszt dostawy, do zapłaty) – teksty ze strony."""
        # TODO (krok B3): zwróć krotkę trzech tekstów
        raise NotImplementedError("krok B3")

    # TODO (krok B3): metody bledy(), jest_wynik(), jest_info_o_kodzie()
