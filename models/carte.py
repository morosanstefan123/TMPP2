import copy
from abc import ABC, abstractmethod

class Carte:
    """Clasa care reprezintă o carte în bibliotecă."""
    def __init__(self, titlu: str = "", autor: str = "", isbn: str = "", gen: str = "Necunoscut"):
        self._titlu = titlu
        self._autor = autor
        self._isbn = isbn
        self._gen = gen
        self._disponibila = True

    @property
    def titlu(self):
        return self._titlu

    def obtine_informatii(self) -> str:
        status = "Disponibilă" if self._disponibila else "Împrumutată"
        return f"'{self._titlu}' de {self._autor} (ISBN: {self._isbn}) - {status} [Gen: {self._gen}]"

    def imprumuta(self) -> bool:
        if self._disponibila:
            self._disponibila = False
            return True
        return False

    def returneaza(self) -> None:
        self._disponibila = True

    def clone(self) -> 'Carte':
        """
        Prototype Pattern: creează o copie profundă independentă a cărții.
        """
        return copy.deepcopy(self)

class CarteDecorator(ABC):
    def __init__(self, carte: Carte):
        self._carte = carte

    def obtine_informatii(self) -> str:
        return self._carte.obtine_informatii()


class CarteCuAutograf(CarteDecorator):
    def obtine_informatii(self) -> str:
        return self._carte.obtine_informatii() + " [+ Autograf autor]"


class CarteEditieLimitata(CarteDecorator):
    def obtine_informatii(self) -> str:
        return self._carte.obtine_informatii() + " [+ Ediție limitată]"