# models/command.py
from abc import ABC, abstractmethod
from typing import List
from .membru import Membru
from .carte import Carte


class Comanda(ABC):
    """
    Command Pattern:
    Interfață comună pentru comenzile din sistem.
    """

    @abstractmethod
    def executa(self) -> str:
        pass

    @abstractmethod
    def anuleaza(self) -> str:
        pass


class ComandaImprumutaCarte(Comanda):
    """
    Comandă concretă pentru împrumutarea unei cărți.
    """

    def __init__(self, membru: Membru, carte: Carte):
        self._membru = membru
        self._carte = carte
        self._executata = False

    def executa(self) -> str:
        if self._membru.imprumuta_carte(self._carte):
            self._executata = True
            return f"Comandă executată: {self._membru.nume} a împrumutat '{self._carte.titlu}'."

        return "Comanda nu a putut fi executată: carte indisponibilă."

    def anuleaza(self) -> str:
        if self._executata and self._membru.returneaza_carte(self._carte):
            self._executata = False
            return f"Undo: împrumutul pentru '{self._carte.titlu}' a fost anulat."

        return "Undo imposibil: comanda nu fusese executată."


class ComandaReturneazaCarte(Comanda):
    """
    Comandă concretă pentru returnarea unei cărți.
    """

    def __init__(self, membru: Membru, carte: Carte):
        self._membru = membru
        self._carte = carte
        self._executata = False

    def executa(self) -> str:
        if self._membru.returneaza_carte(self._carte):
            self._executata = True
            return f"Comandă executată: {self._membru.nume} a returnat '{self._carte.titlu}'."

        return "Comanda nu a putut fi executată: cartea nu era împrumutată de acest membru."

    def anuleaza(self) -> str:
        if self._executata and self._membru.imprumuta_carte(self._carte):
            self._executata = False
            return f"Undo: returnarea pentru '{self._carte.titlu}' a fost anulată."

        return "Undo imposibil."


class ManagerComenzi:
    """
    Invoker:
    Execută comenzi și permite undo pentru ultima comandă.
    """

    def __init__(self):
        self._istoric: List[Comanda] = []

    def executa_comanda(self, comanda: Comanda) -> str:
        rezultat = comanda.executa()

        if "executată" in rezultat:
            self._istoric.append(comanda)

        return rezultat

    def undo_ultima_comanda(self) -> str:
        if not self._istoric:
            return "Nu există comenzi pentru undo."

        ultima_comanda = self._istoric.pop()
        return ultima_comanda.anuleaza()