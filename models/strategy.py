# models/strategy.py
from abc import ABC, abstractmethod
from typing import List
from .carte import Carte


class StrategieCautare(ABC):
    """
    Strategy Pattern:
    Interfață comună pentru diferite metode de căutare a cărților.
    """

    @abstractmethod
    def cauta(self, carti: List[Carte], termen: str) -> List[Carte]:
        pass


class CautareDupaTitlu(StrategieCautare):
    def cauta(self, carti: List[Carte], termen: str) -> List[Carte]:
        return [carte for carte in carti if termen.lower() in carte._titlu.lower()]


class CautareDupaAutor(StrategieCautare):
    def cauta(self, carti: List[Carte], termen: str) -> List[Carte]:
        return [carte for carte in carti if termen.lower() in carte._autor.lower()]


class CautareDupaGen(StrategieCautare):
    def cauta(self, carti: List[Carte], termen: str) -> List[Carte]:
        return [carte for carte in carti if termen.lower() in carte._gen.lower()]


class MotorCautareBiblioteca:
    """
    Contextul Strategy:
    Poate schimba strategia de căutare în timpul rulării.
    """

    def __init__(self, strategie: StrategieCautare):
        self._strategie = strategie

    def seteaza_strategie(self, strategie: StrategieCautare) -> None:
        self._strategie = strategie

    def cauta(self, carti: List[Carte], termen: str) -> List[Carte]:
        return self._strategie.cauta(carti, termen)