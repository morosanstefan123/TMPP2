from .carte import Carte

class CarteBuilder:
    """
    Builder Pattern: Construiește o Carte pas cu pas, permite configurare flexibilă.
    """
    def __init__(self):
        self._carte = Carte()

    def titlu(self, titlu: str) -> 'CarteBuilder':
        self._carte._titlu = titlu
        return self

    def autor(self, autor: str) -> 'CarteBuilder':
        self._carte._autor = autor
        return self

    def isbn(self, isbn: str) -> 'CarteBuilder':
        self._carte._isbn = isbn
        return self

    def gen(self, gen: str) -> 'CarteBuilder':
        self._carte._gen = gen
        return self

    def build(self) -> Carte:
        """Returnează cartea construită."""
        return self._carte