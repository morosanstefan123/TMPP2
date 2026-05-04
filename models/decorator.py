# models/decorator.py
from abc import ABC, abstractmethod


class Notificare(ABC):
    """
    Componenta de bază pentru Decorator Pattern.
    """

    @abstractmethod
    def trimite(self, mesaj: str) -> str:
        pass


class NotificareSimpla(Notificare):
    """
    Notificare de bază.
    """

    def trimite(self, mesaj: str) -> str:
        return f"Notificare simplă: {mesaj}"


class NotificareDecorator(Notificare):
    """
    Decorator abstract.
    Învelește o notificare existentă și permite extinderea ei.
    """

    def __init__(self, notificare: Notificare):
        self._notificare = notificare

    def trimite(self, mesaj: str) -> str:
        return self._notificare.trimite(mesaj)


class NotificareEmailDecorator(NotificareDecorator):
    """
    Adaugă trimitere prin email.
    """

    def trimite(self, mesaj: str) -> str:
        rezultat = self._notificare.trimite(mesaj)
        return rezultat + f"\nEmail trimis: {mesaj}"


class NotificareSMSDecorator(NotificareDecorator):
    """
    Adaugă trimitere prin SMS.
    """

    def trimite(self, mesaj: str) -> str:
        rezultat = self._notificare.trimite(mesaj)
        return rezultat + f"\nSMS trimis: {mesaj}"


class NotificarePushDecorator(NotificareDecorator):
    """
    Adaugă notificare push.
    """

    def trimite(self, mesaj: str) -> str:
        rezultat = self._notificare.trimite(mesaj)
        return rezultat + f"\nPush notification trimis: {mesaj}"