# models/flyweight.py

class DetaliiCarteFlyweight:
    """
    Flyweight Pattern:
    Conține date comune partajate între mai multe exemplare ale aceleiași cărți.
    """

    def __init__(self, titlu: str, autor: str, gen: str):
        self.titlu = titlu
        self.autor = autor
        self.gen = gen

    def afiseaza_detalii(self) -> str:
        return f"{self.titlu} de {self.autor} [Gen: {self.gen}]"


class FabricaFlyweightCarte:
    """
    Factory pentru Flyweight:
    Reutilizează obiectele deja create pentru a economisi memorie.
    """

    _detalii_partajate = {}

    @classmethod
    def obtine_detalii(cls, titlu: str, autor: str, gen: str) -> DetaliiCarteFlyweight:
        cheie = (titlu, autor, gen)

        if cheie not in cls._detalii_partajate:
            cls._detalii_partajate[cheie] = DetaliiCarteFlyweight(titlu, autor, gen)

        return cls._detalii_partajate[cheie]

    @classmethod
    def numar_obiecte_create(cls) -> int:
        return len(cls._detalii_partajate)


class ExemplarCarte:
    """
    Reprezintă un exemplar concret al unei cărți.
    Are date unice, dar folosește detalii comune prin Flyweight.
    """

    def __init__(self, id_exemplar: str, isbn: str, detalii: DetaliiCarteFlyweight):
        self.id_exemplar = id_exemplar
        self.isbn = isbn
        self.disponibila = True
        self.detalii = detalii

    def afiseaza(self) -> str:
        status = "Disponibilă" if self.disponibila else "Împrumutată"
        return f"Exemplar {self.id_exemplar} | ISBN: {self.isbn} | {self.detalii.afiseaza_detalii()} - {status}"