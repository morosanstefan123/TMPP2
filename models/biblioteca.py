from typing import List
from .carte import Carte
from .membru import Membru
from abc import ABC, abstractmethod

class Biblioteca:
    """
    Singleton: Asigură că există doar o singură instanță a bibliotecii în aplicație.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Creare instanță Singleton pentru Biblioteca...")
            cls._instance = super(Biblioteca, cls).__new__(cls)
            cls._instance._carti: List[Carte] = []
            cls._instance._membri: List[Membru] = []
        return cls._instance

    def adauga_carte(self, carte: Carte) -> None:
        self._carti.append(carte)

    def adauga_membru(self, membru: Membru) -> None:
        self._membri.append(membru)

    def imprumuta_carte(self, membru: Membru, isbn: str) -> str:
        carte = next((c for c in self._carti if c._isbn == isbn), None)
        if carte and membru.imprumuta_carte(carte):
            return f"{membru.nume} a împrumutat '{carte.titlu}'"
        return "Nu se poate împrumuta cartea"

    def cauta_carti(self, cuvant_cheie: str) -> List[Carte]:
        return [c for c in self._carti if cuvant_cheie.lower() in c._titlu.lower() or cuvant_cheie.lower() in c._autor.lower()]

    def __str__(self):
        return f"Bibliotecă Singleton: {len(self._carti)} cărți, {len(self._membri)} membri"

class ProcesImprumutTemplate(ABC):
    """Template Method: definește scheletul procesului de împrumut"""
    
    def proces_imprumut(self, membru: Membru, carte: Carte) -> str:
        if not self.verifica_disponibilitate(carte):
            return "Carte indisponibilă"
        
        self.inregistreaza_imprumut(membru, carte)
        self.notifica_utilizator(membru, carte)
        self.actualizeaza_stoc(carte)
        return self.finalizeaza_proces(membru, carte)

    def verifica_disponibilitate(self, carte: Carte) -> bool:
        return carte._disponibila

    @abstractmethod
    def inregistreaza_imprumut(self, membru: Membru, carte: Carte) -> None:
        pass

    def notifica_utilizator(self, membru: Membru, carte: Carte) -> None:
        print(f"Notificare: {membru.nume}, împrumutat '{carte.titlu}'")

    def actualizeaza_stoc(self, carte: Carte) -> None:
        carte.imprumuta()

    @abstractmethod
    def finalizeaza_proces(self, membru: Membru, carte: Carte) -> str:
        pass


class ProcesImprumutStandard(ProcesImprumutTemplate):
    """Implementare standard"""
    
    def inregistreaza_imprumut(self, membru: Membru, carte: Carte) -> None:
        membru._carti_imprumutate.append(carte)

    def finalizeaza_proces(self, membru: Membru, carte: Carte) -> str:
        return f"Împrumut standard finalizat pentru {membru.nume}"