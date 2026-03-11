from abc import ABC, abstractmethod

class Persoana(ABC):
    """Clasă abstractă de bază pentru toate persoanele din sistem."""
    def __init__(self, nume: str, email: str):
        self._nume = nume          # encapsulare (protected)
        self._email = email

    @property
    def nume(self):
        return self._nume

    @abstractmethod
    def obtine_detalii(self) -> str:
        """Metodă abstractă - trebuie implementată în subclase."""
        pass