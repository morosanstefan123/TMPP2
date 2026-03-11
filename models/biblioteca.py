from typing import List
from .carte import Carte
from .membru import Membru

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