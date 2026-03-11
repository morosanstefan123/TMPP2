from models.persoana import Persoana
from typing import List

class Membru(Persoana):
    """Reprezintă un membru al bibliotecii (moștenire din Persoana)."""
    def __init__(self, nume: str, email: str, id_membru: str):
        super().__init__(nume, email)
        self._id_membru = id_membru
        self._carti_imprumutate: List['Carte'] = []

    def obtine_detalii(self) -> str:
        return f"Membru: {self.nume} (ID: {self._id_membru}), Email: {self._email}"

    def imprumuta_carte(self, carte: 'Carte') -> bool:
        if carte.imprumuta():
            self._carti_imprumutate.append(carte)
            return True
        return False

    def returneaza_carte(self, carte: 'Carte') -> bool:
        if carte in self._carti_imprumutate:
            carte.returneaza()
            self._carti_imprumutate.remove(carte)
            return True
        return False