# main.py - Sistem de Management Bibliotecă Online
# Laborator 1: OOP + SOLID
# Laborator 2: Factory Method + Abstract Factory
# Laborator 3: Builder + Prototype + Singleton
# Student: Stefan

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
    
    print("\n" + "="*60 + "\n")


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
    
    print("\n" + "="*60 + "\n")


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
    
    print("\n" + "="*60 + "\n")


def demo_laborator_3():
    """Demonstrație Builder, Prototype, Singleton - Laborator 3"""
    print("=== DEMO LABORATOR 3 - BUILDER, PROTOTYPE, SINGLETON ===\n")

    # Singleton
    print("Test Singleton:")
    bib1 = Biblioteca()
    bib2 = Biblioteca()
    print("bib1 is bib2 →", bib1 is bib2)          # True
    print(bib1)                                     # afișează info singleton
    print()

    # Builder
    print("Test Builder:")
    builder = CarteBuilder()
    carte_noua = (builder
                  .titlu("The Pragmatic Programmer")
                  .autor("Andrew Hunt & David Thomas")
                  .isbn("978-0201616224")
                  .gen("Programare")
                  .build())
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
    print("Sunt aceeași instanță?", carte_originala is carte_copie)  # False
    print("\n" + "="*60 + "\n")


def main():
    demo_laborator_1()
    demo_factory_method()
    demo_abstract_factory()
    demo_laborator_3()


if __name__ == "__main__":
    main()