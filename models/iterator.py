# models/iterator.py
from typing import List, Iterator
from .carte import Carte


class ColectieCarti:
    """
    Iterator Pattern:
    Colecție care permite parcurgerea cărților fără a expune structura internă.
    """

    def __init__(self):
        self._carti: List[Carte] = []

    def adauga_carte(self, carte: Carte) -> None:
        self._carti.append(carte)

    def __iter__(self) -> Iterator[Carte]:
        return IteratorCarti(self._carti)


class IteratorCarti:
    """
    Iterator concret pentru colecția de cărți.
    """

    def __init__(self, carti: List[Carte]):
        self._carti = carti
        self._pozitie = 0

    def __iter__(self):
        return self

    def __next__(self) -> Carte:
        if self._pozitie >= len(self._carti):
            raise StopIteration

        carte = self._carti[self._pozitie]
        self._pozitie += 1
        return carte