# models/memento.py
import copy
from typing import List
from .carte import Carte


class BibliotecaMemento:
    """
    Memento Pattern:
    Salvează starea internă a unei liste de cărți.
    """

    def __init__(self, stare_carti: List[Carte]):
        self._stare_carti = copy.deepcopy(stare_carti)

    def obtine_stare(self) -> List[Carte]:
        return copy.deepcopy(self._stare_carti)


class BibliotecaOriginator:
    """
    Originator:
    Obiectul a cărui stare poate fi salvată și restaurată.
    """

    def __init__(self):
        self._carti: List[Carte] = []

    def adauga_carte(self, carte: Carte) -> None:
        self._carti.append(carte)

    def sterge_carte_dupa_isbn(self, isbn: str) -> bool:
        carte = next((c for c in self._carti if c._isbn == isbn), None)

        if carte:
            self._carti.remove(carte)
            return True

        return False

    def salveaza_stare(self) -> BibliotecaMemento:
        return BibliotecaMemento(self._carti)

    def restaureaza_stare(self, memento: BibliotecaMemento) -> None:
        self._carti = memento.obtine_stare()

    def afiseaza_carti(self) -> str:
        if not self._carti:
            return "Biblioteca nu conține cărți."

        return "\n".join(carte.obtine_informatii() for carte in self._carti)


class IstoricBiblioteca:
    """
    Caretaker:
    Gestionează istoricul stărilor salvate.
    """

    def __init__(self):
        self._istoric: List[BibliotecaMemento] = []

    def salveaza(self, memento: BibliotecaMemento) -> None:
        self._istoric.append(memento)

    def undo(self):
        if not self._istoric:
            return None

        return self._istoric.pop()