# models/proxy.py
from abc import ABC, abstractmethod
from .membru import Membru


class ContinutCarteDigitala(ABC):
    """
    Interfață comună pentru cartea reală și proxy.
    """

    @abstractmethod
    def citeste(self, membru: Membru) -> str:
        pass


class CarteDigitalaReala(ContinutCarteDigitala):
    """
    Obiectul real care conține accesul la conținutul complet al cărții.
    """

    def __init__(self, titlu: str, continut: str):
        self._titlu = titlu
        self._continut = continut

    def citeste(self, membru: Membru) -> str:
        return f"{membru.nume} citește '{self._titlu}': {self._continut}"


class ProxyCarteDigitala(ContinutCarteDigitala):
    """
    Proxy Pattern:
    Controlează accesul la cartea digitală.
    Doar membrii premium pot citi conținutul complet.
    """

    def __init__(self, carte_reala: CarteDigitalaReala):
        self._carte_reala = carte_reala

    def citeste(self, membru: Membru) -> str:
        if hasattr(membru, "este_premium") and membru.este_premium:
            return self._carte_reala.citeste(membru)

        return f"Acces refuzat pentru {membru.nume}. Este necesar abonament premium."