# models/observer.py
from abc import ABC, abstractmethod
from typing import List


class Observator(ABC):
    """
    Observer Pattern:
    Interfață pentru obiectele care primesc notificări.
    """

    @abstractmethod
    def actualizeaza(self, mesaj: str) -> None:
        pass


class MembruObservator(Observator):
    """
    Observator concret.
    Reprezintă un membru care primește notificări.
    """

    def __init__(self, nume: str):
        self._nume = nume

    def actualizeaza(self, mesaj: str) -> None:
        print(f"Notificare pentru {self._nume}: {mesaj}")


class SubiectCarteDisponibila:
    """
    Subiectul observat.
    Notifică membrii când o carte devine disponibilă.
    """

    def __init__(self, titlu_carte: str):
        self._titlu_carte = titlu_carte
        self._observatori: List[Observator] = []

    def adauga_observator(self, observator: Observator) -> None:
        self._observatori.append(observator)

    def sterge_observator(self, observator: Observator) -> None:
        if observator in self._observatori:
            self._observatori.remove(observator)

    def notifica_observatori(self, mesaj: str) -> None:
        for observator in self._observatori:
            observator.actualizeaza(mesaj)

    def carte_devine_disponibila(self) -> None:
        mesaj = f"Cartea '{self._titlu_carte}' este acum disponibilă."
        self.notifica_observatori(mesaj)