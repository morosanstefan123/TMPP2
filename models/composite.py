# models/composite.py
from abc import ABC, abstractmethod
from typing import List
from .carte import Carte


class ElementBiblioteca(ABC):
    """
    Interfață comună pentru elementele din biblioteca online.
    Poate fi o carte individuală sau o categorie cu mai multe elemente.
    """

    @abstractmethod
    def afiseaza(self, nivel: int = 0) -> str:
        pass


class CarteElement(ElementBiblioteca):
    """
    Leaf în Composite Pattern.
    Reprezintă o carte individuală.
    """

    def __init__(self, carte: Carte):
        self._carte = carte

    def afiseaza(self, nivel: int = 0) -> str:
        indentare = "  " * nivel
        return f"{indentare}- {self._carte.obtine_informatii()}"


class CategorieCarte(ElementBiblioteca):
    """
    Composite Pattern:
    O categorie poate conține cărți sau alte subcategorii.
    """

    def __init__(self, nume: str):
        self._nume = nume
        self._elemente: List[ElementBiblioteca] = []

    def adauga(self, element: ElementBiblioteca) -> None:
        self._elemente.append(element)

    def sterge(self, element: ElementBiblioteca) -> None:
        if element in self._elemente:
            self._elemente.remove(element)

    def afiseaza(self, nivel: int = 0) -> str:
        indentare = "  " * nivel
        rezultat = f"{indentare}+ Categoria: {self._nume}\n"

        for element in self._elemente:
            rezultat += element.afiseaza(nivel + 1) + "\n"

        return rezultat.rstrip()