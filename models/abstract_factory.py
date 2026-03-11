# models/abstract_factory.py
from abc import ABC, abstractmethod
from .carte import Carte

# Interfață pentru familia de produse
class AbstractFactoryCarte(ABC):
    @abstractmethod
    def creeaza_carte(self) -> Carte:
        pass
    
    @abstractmethod
    def creeaza_eticheta(self) -> str:
        """Exemplu de produs auxiliar din aceeași familie."""
        pass

# Produs auxiliar simplu
class Eticheta:
    def __init__(self, text: str):
        self.text = text
    
    def afiseaza(self) -> str:
        return self.text

# Fabrici concrete
class FabricaStiinta(AbstractFactoryCarte):
    def creeaza_carte(self) -> Carte:
        return CarteStiinta()
    
    def creeaza_eticheta(self) -> str:
        return Eticheta("Conținut științific verificat").afiseaza()

class CarteStiinta(Carte):
    def __init__(self):
        super().__init__("", "", "")
        self._gen = "Știință"
    
    def obtine_informatii(self) -> str:
        return super().obtine_informatii() + f" [Gen: {self._gen}]"

# Alta fabrică exemplu
class FabricaCopii(AbstractFactoryCarte):
    def creeaza_carte(self) -> Carte:
        return CarteCopii()
    
    def creeaza_eticheta(self) -> str:
        return Eticheta("Potrivit pentru 6-12 ani").afiseaza()

class CarteCopii(Carte):
    def __init__(self):
        super().__init__("", "", "")
        self._gen = "Copii"
    
    def obtine_informatii(self) -> str:
        return super().obtine_informatii() + f" [Gen: {self._gen}]"