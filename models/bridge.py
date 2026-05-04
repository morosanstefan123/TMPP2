# models/bridge.py
from abc import ABC, abstractmethod


class PlatformaAfisare(ABC):
    """
    Implementor pentru Bridge Pattern.
    Definește modul în care conținutul este afișat.
    """

    @abstractmethod
    def afiseaza(self, continut: str) -> str:
        pass


class PlatformaWeb(PlatformaAfisare):
    def afiseaza(self, continut: str) -> str:
        return f"Afișare pe platforma WEB: {continut}"


class PlatformaMobil(PlatformaAfisare):
    def afiseaza(self, continut: str) -> str:
        return f"Afișare pe aplicația MOBILĂ: {continut}"


class ContinutBiblioteca(ABC):
    """
    Abstracția pentru Bridge Pattern.
    Conținutul poate fi afișat pe platforme diferite.
    """

    def __init__(self, platforma: PlatformaAfisare):
        self._platforma = platforma

    @abstractmethod
    def prezinta(self) -> str:
        pass


class ContinutCarte(ContinutBiblioteca):
    def __init__(self, titlu: str, autor: str, platforma: PlatformaAfisare):
        super().__init__(platforma)
        self._titlu = titlu
        self._autor = autor

    def prezinta(self) -> str:
        continut = f"Carte: '{self._titlu}' de {self._autor}"
        return self._platforma.afiseaza(continut)


class ContinutRevista(ContinutBiblioteca):
    def __init__(self, titlu: str, numar: int, platforma: PlatformaAfisare):
        super().__init__(platforma)
        self._titlu = titlu
        self._numar = numar

    def prezinta(self) -> str:
        continut = f"Revistă: '{self._titlu}', numărul {self._numar}"
        return self._platforma.afiseaza(continut)