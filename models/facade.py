# models/facade.py
from .biblioteca import Biblioteca
from .carte import Carte
from .membru import Membru


class ServiciuCautare:
    """
    Subsystem: caută cărți în bibliotecă.
    """

    def cauta_dupa_isbn(self, biblioteca: Biblioteca, isbn: str):
        for carte in biblioteca._carti:
            if carte._isbn == isbn:
                return carte
        return None


class ServiciuValidareMembru:
    """
    Subsystem: verifică dacă membrul există în bibliotecă.
    """

    def membru_exista(self, biblioteca: Biblioteca, membru: Membru) -> bool:
        return membru in biblioteca._membri


class ServiciuImprumut:
    """
    Subsystem: gestionează logica efectivă de împrumut.
    """

    def imprumuta(self, membru: Membru, carte: Carte) -> str:
        if membru.imprumuta_carte(carte):
            return f"{membru.nume} a împrumutat cartea '{carte.titlu}'"
        return "Cartea nu poate fi împrumutată."


class BibliotecaFacade:
    """
    Facade Pattern:
    Oferă o interfață simplă pentru operațiuni complexe din bibliotecă.
    """

    def __init__(self, biblioteca: Biblioteca):
        self._biblioteca = biblioteca
        self._serviciu_cautare = ServiciuCautare()
        self._serviciu_validare = ServiciuValidareMembru()
        self._serviciu_imprumut = ServiciuImprumut()

    def inregistreaza_carte(self, carte: Carte) -> str:
        self._biblioteca.adauga_carte(carte)
        return f"Cartea '{carte.titlu}' a fost adăugată în bibliotecă."

    def inregistreaza_membru(self, membru: Membru) -> str:
        self._biblioteca.adauga_membru(membru)
        return f"Membrul {membru.nume} a fost înregistrat."

    def imprumuta_carte_simplu(self, membru: Membru, isbn: str) -> str:
        if not self._serviciu_validare.membru_exista(self._biblioteca, membru):
            return "Membrul nu este înregistrat în bibliotecă."

        carte = self._serviciu_cautare.cauta_dupa_isbn(self._biblioteca, isbn)

        if carte is None:
            return "Cartea nu a fost găsită."

        return self._serviciu_imprumut.imprumuta(membru, carte)