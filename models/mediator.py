# models/mediator.py
from abc import ABC, abstractmethod


class MediatorBiblioteca(ABC):
    @abstractmethod
    def trimite_mesaj(self, expeditor: str, destinatar: str, mesaj: str) -> str:
        pass


class BibliotecaMediatorConcret(MediatorBiblioteca):
    def __init__(self):
        self._participanti = {}

    def inregistreaza(self, participant) -> None:
        self._participanti[participant.nume] = participant
        participant.mediator = self

    def trimite_mesaj(self, expeditor: str, destinatar: str, mesaj: str) -> str:
        if destinatar in self._participanti:
            return self._participanti[destinatar].primeste_mesaj(expeditor, mesaj)

        return f"Destinatarul {destinatar} nu există în mediator."


class ParticipantBiblioteca:
    def __init__(self, nume: str):
        self.nume = nume
        self.mediator = None

    def trimite_mesaj(self, destinatar: str, mesaj: str) -> str:
        if self.mediator:
            return self.mediator.trimite_mesaj(self.nume, destinatar, mesaj)

        return "Participantul nu este conectat la mediator."

    def primeste_mesaj(self, expeditor: str, mesaj: str) -> str:
        return f"{self.nume} a primit mesaj de la {expeditor}: {mesaj}"


class MembruMediator(ParticipantBiblioteca):
    pass


class BibliotecarMediator(ParticipantBiblioteca):
    pass


class ServiciuNotificariMediator(ParticipantBiblioteca):
    pass