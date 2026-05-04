# models/template_method.py
from abc import ABC, abstractmethod


class GeneratorRaport(ABC):
    """
    Template Method Pattern:
    Definește scheletul general pentru generarea unui raport.
    """

    def genereaza_raport(self) -> str:
        rezultat = []
        rezultat.append(self.genereaza_antet())
        rezultat.append(self.genereaza_continut())
        rezultat.append(self.genereaza_footer())
        return "\n".join(rezultat)

    def genereaza_antet(self) -> str:
        return "=== RAPORT BIBLIOTECĂ ONLINE ==="

    @abstractmethod
    def genereaza_continut(self) -> str:
        pass

    def genereaza_footer(self) -> str:
        return "=== SFÂRȘIT RAPORT ==="


class RaportCarti(GeneratorRaport):
    def __init__(self, numar_carti: int):
        self._numar_carti = numar_carti

    def genereaza_continut(self) -> str:
        return f"Raport cărți: biblioteca conține {self._numar_carti} cărți."


class RaportMembri(GeneratorRaport):
    def __init__(self, numar_membri: int):
        self._numar_membri = numar_membri

    def genereaza_continut(self) -> str:
        return f"Raport membri: biblioteca are {self._numar_membri} membri înregistrați."


class RaportImprumuturi(GeneratorRaport):
    def __init__(self, numar_imprumuturi: int):
        self._numar_imprumuturi = numar_imprumuturi

    def genereaza_continut(self) -> str:
        return f"Raport împrumuturi: există {self._numar_imprumuturi} împrumuturi active."