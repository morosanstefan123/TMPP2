# models/membru.py
from models.persoana import Persoana
from typing import List


class Membru(Persoana):
    """Reprezintă un membru al bibliotecii."""

    def __init__(self, nume: str, email: str, id_membru: str, este_premium: bool = False):
        super().__init__(nume, email)
        self._id_membru = id_membru
        self._este_premium = este_premium
        self._carti_imprumutate: List['Carte'] = []

    @property
    def este_premium(self) -> bool:
        return self._este_premium

    def obtine_detalii(self) -> str:
        tip = "Premium" if self._este_premium else "Standard"
        return f"Membru {tip}: {self.nume} (ID: {self._id_membru}), Email: {self._email}"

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