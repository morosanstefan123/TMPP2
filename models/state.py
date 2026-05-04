# models/state.py
from abc import ABC, abstractmethod


class StareCarte(ABC):
    @abstractmethod
    def imprumuta(self, context) -> str:
        pass

    @abstractmethod
    def returneaza(self, context) -> str:
        pass

    @abstractmethod
    def rezerva(self, context) -> str:
        pass


class StareDisponibila(StareCarte):
    def imprumuta(self, context) -> str:
        context.seteaza_stare(StareImprumutata())
        return f"Cartea '{context.titlu}' a fost împrumutată."

    def returneaza(self, context) -> str:
        return f"Cartea '{context.titlu}' este deja disponibilă."

    def rezerva(self, context) -> str:
        context.seteaza_stare(StareRezervata())
        return f"Cartea '{context.titlu}' a fost rezervată."


class StareImprumutata(StareCarte):
    def imprumuta(self, context) -> str:
        return f"Cartea '{context.titlu}' este deja împrumutată."

    def returneaza(self, context) -> str:
        context.seteaza_stare(StareDisponibila())
        return f"Cartea '{context.titlu}' a fost returnată și este disponibilă."

    def rezerva(self, context) -> str:
        context.seteaza_stare(StareRezervata())
        return f"Cartea '{context.titlu}' este împrumutată, dar a fost rezervată pentru următorul membru."


class StareRezervata(StareCarte):
    def imprumuta(self, context) -> str:
        context.seteaza_stare(StareImprumutata())
        return f"Cartea rezervată '{context.titlu}' a fost acum împrumutată."

    def returneaza(self, context) -> str:
        context.seteaza_stare(StareDisponibila())
        return f"Rezervarea pentru '{context.titlu}' a fost anulată. Cartea este disponibilă."

    def rezerva(self, context) -> str:
        return f"Cartea '{context.titlu}' este deja rezervată."


class CarteCuStare:
    def __init__(self, titlu: str):
        self.titlu = titlu
        self._stare = StareDisponibila()

    def seteaza_stare(self, stare: StareCarte) -> None:
        self._stare = stare

    def imprumuta(self) -> str:
        return self._stare.imprumuta(self)

    def returneaza(self) -> str:
        return self._stare.returneaza(self)

    def rezerva(self) -> str:
        return self._stare.rezerva(self)

    def stare_curenta(self) -> str:
        return self._stare.__class__.__name__