# models/factory_method.py
from abc import ABC, abstractmethod
from .carte import Carte

# Interfața / clasa de bază pentru Carte rămâne aceeași (din Lab 1)

# Creator abstract cu Factory Method
class CreatorCarte(ABC):
    """Clasa abstractă care definește Factory Method-ul."""
    
    @abstractmethod
    def factory_method(self) -> Carte:
        """Metoda fabrică - returnează o Carte concretă."""
        pass
    
    def creeaza_si_descrie_carte(self, titlu: str, autor: str, isbn: str) -> str:
        """Metodă template care folosește factory_method."""
        carte = self.factory_method()
        carte._titlu = titlu
        carte._autor = autor
        carte._isbn = isbn
        return f"Creată carte: {carte.obtine_informatii()}"

# Fabrici concrete
class FabricaFicțiune(CreatorCarte):
    def factory_method(self) -> Carte:
        return CarteFicțiune()

class FabricaNonFicțiune(CreatorCarte):
    def factory_method(self) -> Carte:
        return CarteNonFicțiune()

# Clase concrete de cărți (extind Carte din Lab 1)
class CarteFicțiune(Carte):
    def __init__(self):
        super().__init__("", "", "")
        self._gen = "Ficțiune"

    def obtine_informatii(self) -> str:
        return super().obtine_informatii() + f" [Gen: {self._gen}]"

class CarteNonFicțiune(Carte):
    def __init__(self):
        super().__init__("", "", "")
        self._gen = "Non-Ficțiune"

    def obtine_informatii(self) -> str:
        return super().obtine_informatii() + f" [Gen: {self._gen}]"