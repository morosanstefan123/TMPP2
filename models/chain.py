# models/chain.py
from abc import ABC, abstractmethod


class CerereImprumut:
    def __init__(self, nume_membru: str, titlu_carte: str, nivel_prioritate: int):
        self.nume_membru = nume_membru
        self.titlu_carte = titlu_carte
        self.nivel_prioritate = nivel_prioritate


class HandlerCerere(ABC):
    def __init__(self):
        self._urmatorul_handler = None

    def seteaza_urmatorul(self, handler):
        self._urmatorul_handler = handler
        return handler

    def proceseaza(self, cerere: CerereImprumut) -> str:
        if self.poate_procesa(cerere):
            return self.rezolva(cerere)

        if self._urmatorul_handler:
            return self._urmatorul_handler.proceseaza(cerere)

        return "Cererea nu poate fi procesată."

    @abstractmethod
    def poate_procesa(self, cerere: CerereImprumut) -> bool:
        pass

    @abstractmethod
    def rezolva(self, cerere: CerereImprumut) -> str:
        pass


class BibliotecarHandler(HandlerCerere):
    def poate_procesa(self, cerere: CerereImprumut) -> bool:
        return cerere.nivel_prioritate <= 1

    def rezolva(self, cerere: CerereImprumut) -> str:
        return f"Bibliotecarul a aprobat cererea pentru '{cerere.titlu_carte}'."


class ManagerBibliotecaHandler(HandlerCerere):
    def poate_procesa(self, cerere: CerereImprumut) -> bool:
        return cerere.nivel_prioritate <= 2

    def rezolva(self, cerere: CerereImprumut) -> str:
        return f"Managerul bibliotecii a aprobat cererea pentru '{cerere.titlu_carte}'."


class AdministratorHandler(HandlerCerere):
    def poate_procesa(self, cerere: CerereImprumut) -> bool:
        return cerere.nivel_prioritate <= 3

    def rezolva(self, cerere: CerereImprumut) -> str:
        return f"Administratorul a aprobat cererea specială pentru '{cerere.titlu_carte}'."