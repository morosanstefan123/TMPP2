# models/adapter.py
from .carte import Carte


class CarteExternaAPI:
    """
    Simulează o carte primită dintr-un sistem extern/API.
    Observă că numele atributelor sunt diferite față de clasa noastră Carte.
    """

    def __init__(self, book_title: str, book_author: str, code: str, category: str):
        self.book_title = book_title
        self.book_author = book_author
        self.code = code
        self.category = category

    def get_external_data(self) -> dict:
        return {
            "book_title": self.book_title,
            "book_author": self.book_author,
            "code": self.code,
            "category": self.category
        }


class CarteExternaAdapter:
    """
    Adapter Pattern:
    Transformă o carte externă într-un obiect compatibil cu sistemul nostru intern.
    """

    def __init__(self, carte_externa: CarteExternaAPI):
        self._carte_externa = carte_externa

    def transforma_in_carte(self) -> Carte:
        data = self._carte_externa.get_external_data()

        return Carte(
            titlu=data["book_title"],
            autor=data["book_author"],
            isbn=data["code"],
            gen=data["category"]
        )