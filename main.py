# main.py - Sistem de Management Bibliotecă Online
# Laborator 1: OOP + SOLID
# Laborator 2: Factory Method + Abstract Factory
# Laborator 3: Builder + Prototype + Singleton
# Laborator 4: Adapter + Composite + Facade

from models.membru import Membru
from models.carte import Carte
from models.biblioteca import Biblioteca

# === IMPORTURI PENTRU FACTORY METHOD (Lab 2) ===
from models.factory_method import (
    FabricaFicțiune,
    FabricaNonFicțiune
)

# === IMPORTURI PENTRU ABSTRACT FACTORY (Lab 2) ===
from models.abstract_factory import (
    FabricaStiinta,
    FabricaCopii
)

# === IMPORTURI PENTRU LAB 3 ===
from models.builder import CarteBuilder
from models.biblioteca import ProcesImprumutStandard
from models.carte import CarteCuAutograf, CarteEditieLimitata

# === IMPORTURI PENTRU LAB 4 ===
from models.adapter import CarteExternaAPI, CarteExternaAdapter
from models.composite import CategorieCarte, CarteElement
from models.facade import BibliotecaFacade


def demo_laborator_1():
    """Demonstrație clasică din Laborator 1 (OOP + SOLID)"""
    print("=== DEMO LABORATOR 1 - OOP & SOLID ===")

    biblioteca = Biblioteca()

    carte1 = Carte("Python Crash Course", "Eric Matthes", "978-1593279288")
    carte2 = Carte("Cod Curat", "Robert C. Martin", "978-0132350884")

    biblioteca.adauga_carte(carte1)
    biblioteca.adauga_carte(carte2)

    membru = Membru("Stefan", "stefan@example.com", "M001")
    biblioteca.adauga_membru(membru)

    print(membru.obtine_detalii())
    print(biblioteca.imprumuta_carte(membru, "978-1593279288"))
    print(carte1.obtine_informatii())

    print("\nRezultate căutare pentru 'python':")
    rezultate = biblioteca.cauta_carti("python")
    for c in rezultate:
        print(c.obtine_informatii())

    print("\n" + "=" * 60 + "\n")


def demo_factory_method():
    """Demonstrație Factory Method - Laborator 2"""
    print("=== DEMO LABORATOR 2 - FACTORY METHOD ===")

    fabrica_fictiune = FabricaFicțiune()
    print(fabrica_fictiune.creeaza_si_descrie_carte(
        "Harry Potter și Piatra Filozofală",
        "J.K. Rowling",
        "978-0747532743"
    ))

    fabrica_nonfictiune = FabricaNonFicțiune()
    print(fabrica_nonfictiune.creeaza_si_descrie_carte(
        "Sapiens. Scurtă istorie a omenirii",
        "Yuval Noah Harari",
        "978-9734688180"
    ))

    print("\n" + "=" * 60 + "\n")


def demo_abstract_factory():
    """Demonstrație Abstract Factory - Laborator 2"""
    print("=== DEMO LABORATOR 2 - ABSTRACT FACTORY ===")

    fabrica_stiinta = FabricaStiinta()
    carte_stiinta = fabrica_stiinta.creeaza_carte()
    carte_stiinta._titlu = "Sapiens"
    carte_stiinta._autor = "Yuval Noah Harari"
    carte_stiinta._isbn = "978-0062316097"

    print("Carte creată:", carte_stiinta.obtine_informatii())
    print("Etichetă asociată:", fabrica_stiinta.creeaza_eticheta())

    fabrica_copii = FabricaCopii()
    carte_copii = fabrica_copii.creeaza_carte()
    carte_copii._titlu = "Unde-s eu?"
    carte_copii._autor = "Maurice Sendak"
    carte_copii._isbn = "978-9734623457"

    print("\nCarte creată:", carte_copii.obtine_informatii())
    print("Etichetă asociată:", fabrica_copii.creeaza_eticheta())

    print("\n" + "=" * 60 + "\n")


def demo_laborator_3():
    """Demonstrație Builder, Prototype, Singleton - Laborator 3"""
    print("=== DEMO LABORATOR 3 - BUILDER, PROTOTYPE, SINGLETON ===\n")

    # Singleton
    print("Test Singleton:")
    bib1 = Biblioteca()
    bib2 = Biblioteca()
    print("bib1 is bib2 →", bib1 is bib2)
    print(bib1)
    print()

    # Builder
    print("Test Builder:")
    builder = CarteBuilder()
    carte_noua = (
        builder
        .titlu("The Pragmatic Programmer")
        .autor("Andrew Hunt & David Thomas")
        .isbn("978-0201616224")
        .gen("Programare")
        .build()
    )
    print("Carte construită cu Builder:", carte_noua.obtine_informatii())
    print()

    # Prototype
    print("Test Prototype:")
    carte_originala = Carte("Design Patterns", "Gang of Four", "0-201-63361-2", "Design")
    carte_copie = carte_originala.clone()
    carte_copie._titlu = "Design Patterns - Ediție Revizuită"
    carte_copie._isbn = "NEW-ISBN-2025"

    print("Originală:", carte_originala.obtine_informatii())
    print("Copie modificată:", carte_copie.obtine_informatii())
    print("Sunt aceeași instanță?", carte_originala is carte_copie)

    print("\n" + "=" * 60 + "\n")


def demo_template_method_si_decorator():
    """
    Atenție:
    Acestea țin de laboratoare mai târzii:
    - Decorator = Lab 5
    - Template Method = Lab 7
    Le păstrăm momentan fiindcă deja există în proiect.
    """

    print("=== DEMO Template Method + Decorator ===\n")

    # Template Method
    print("Test Template Method:")
    proces = ProcesImprumutStandard()
    membru = Membru("Stefan", "stefan@example.com", "M001")
    carte = Carte("Test Template", "Autor Test", "ISBN-TM")
    rezultat = proces.proces_imprumut(membru, carte)
    print(rezultat)
    print()

    # Decorator
    print("Test Decorator:")
    carte_base = Carte("Carte Normală", "Autor", "ISBN-DEC")
    carte_autograf = CarteCuAutograf(carte_base)
    carte_editie = CarteEditieLimitata(carte_autograf)
    print("Carte decorată:", carte_editie.obtine_informatii())

    print("\n" + "=" * 60 + "\n")


def demo_laborator_4():
    """Demonstrație Adapter, Composite și Facade - Laborator 4"""
    print("=== DEMO LABORATOR 4 - ADAPTER, COMPOSITE, FACADE ===\n")

    # Adapter
    print("Test Adapter:")
    carte_externa = CarteExternaAPI(
        book_title="Artificial Intelligence: A Modern Approach",
        book_author="Stuart Russell și Peter Norvig",
        code="978-0134610993",
        category="Inteligență Artificială"
    )

    adapter = CarteExternaAdapter(carte_externa)
    carte_adaptata = adapter.transforma_in_carte()

    print("Carte externă transformată în Carte internă:")
    print(carte_adaptata.obtine_informatii())
    print()

    # Composite
    print("Test Composite:")
    categorie_programare = CategorieCarte("Programare")
    categorie_python = CategorieCarte("Python")

    carte_python = Carte("Automate the Boring Stuff with Python", "Al Sweigart", "978-1593279929", "Python")
    carte_clean_code = Carte("Clean Code", "Robert C. Martin", "978-0132350884", "Programare")

    categorie_python.adauga(CarteElement(carte_python))
    categorie_programare.adauga(categorie_python)
    categorie_programare.adauga(CarteElement(carte_clean_code))

    print(categorie_programare.afiseaza())
    print()

    # Facade
    print("Test Facade:")
    biblioteca = Biblioteca()
    facade = BibliotecaFacade(biblioteca)

    membru = Membru("Andrei", "andrei@example.com", "M002")
    carte_facade = Carte("Refactoring", "Martin Fowler", "978-0201485677", "Programare")

    print(facade.inregistreaza_membru(membru))
    print(facade.inregistreaza_carte(carte_facade))
    print(facade.imprumuta_carte_simplu(membru, "978-0201485677"))

    print("\n" + "=" * 60 + "\n")


def main():
    demo_laborator_1()
    demo_factory_method()
    demo_abstract_factory()
    demo_laborator_3()
    demo_laborator_4()
    demo_template_method_si_decorator()


if __name__ == "__main__":
    main()