# main.py - Sistem de Management pentru o Bibliotecă Online
# Laborator 1: OOP + SOLID
# Laborator 2: Factory Method + Abstract Factory
# Laborator 3: Builder + Prototype + Singleton
# Laborator 4: Adapter + Composite + Facade
# Laborator 5: Flyweight + Decorator + Bridge + Proxy
# Laborator 6: Strategy + Observer + Command + Memento + Iterator
# Laborator 7: Chain of Responsibility + State + Mediator + Template Method + Visitor

from models.membru import Membru
from models.carte import Carte
from models.biblioteca import Biblioteca

from models.factory_method import (
    FabricaFicțiune,
    FabricaNonFicțiune
)

from models.abstract_factory import (
    FabricaStiinta,
    FabricaCopii
)

from models.builder import CarteBuilder
from models.biblioteca import ProcesImprumutStandard
from models.carte import CarteCuAutograf, CarteEditieLimitata

from models.adapter import CarteExternaAPI, CarteExternaAdapter
from models.composite import CategorieCarte, CarteElement
from models.facade import BibliotecaFacade

from models.flyweight import FabricaFlyweightCarte, ExemplarCarte
from models.decorator import (
    NotificareSimpla,
    NotificareEmailDecorator,
    NotificareSMSDecorator,
    NotificarePushDecorator
)
from models.bridge import (
    PlatformaWeb,
    PlatformaMobil,
    ContinutCarte,
    ContinutRevista
)
from models.proxy import CarteDigitalaReala, ProxyCarteDigitala

from models.strategy import (
    MotorCautareBiblioteca,
    CautareDupaTitlu,
    CautareDupaAutor,
    CautareDupaGen
)
from models.observer import (
    MembruObservator,
    SubiectCarteDisponibila
)
from models.command import (
    ManagerComenzi,
    ComandaImprumutaCarte,
    ComandaReturneazaCarte
)
from models.memento import (
    BibliotecaOriginator,
    IstoricBiblioteca
)
from models.iterator import ColectieCarti

from models.chain import (
    CerereImprumut,
    BibliotecarHandler,
    ManagerBibliotecaHandler,
    AdministratorHandler
)
from models.state import CarteCuStare
from models.mediator import (
    BibliotecaMediatorConcret,
    MembruMediator,
    BibliotecarMediator,
    ServiciuNotificariMediator
)
from models.template_method import (
    RaportCarti,
    RaportMembri,
    RaportImprumuturi
)
from models.visitor import (
    CarteExportabila,
    MembruExportabil,
    ExportCSVVisitor,
    ExportJSONVisitor,
    ExportXMLVisitor
)


def linie_separator():
    print("\n" + "=" * 70 + "\n")


def demo_laborator_1():
    """Demonstrație pentru Laboratorul 1: OOP și principiile SOLID."""
    print("=== LABORATOR 1 - OOP ȘI SOLID ===")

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

    print("\nRezultate căutare pentru cuvântul 'python':")
    rezultate = biblioteca.cauta_carti("python")

    for carte in rezultate:
        print(carte.obtine_informatii())

    linie_separator()


def demo_factory_method():
    """Demonstrație pentru paternul Factory Method."""
    print("=== LABORATOR 2 - FACTORY METHOD ===")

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

    linie_separator()


def demo_abstract_factory():
    """Demonstrație pentru paternul Abstract Factory."""
    print("=== LABORATOR 2 - ABSTRACT FACTORY ===")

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

    linie_separator()


def demo_laborator_2():
    """Demonstrație completă pentru Laboratorul 2."""
    print("=== LABORATOR 2 - PATERNURI CREAȚIONALE ===\n")
    demo_factory_method()
    demo_abstract_factory()


def demo_laborator_3():
    """Demonstrație pentru Builder, Prototype și Singleton."""
    print("=== LABORATOR 3 - BUILDER, PROTOTYPE, SINGLETON ===\n")

    print("Test Singleton:")
    bib1 = Biblioteca()
    bib2 = Biblioteca()
    print("bib1 este aceeași instanță ca bib2:", bib1 is bib2)
    print(bib1)
    print()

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

    print("Test Prototype:")
    carte_originala = Carte("Design Patterns", "Gang of Four", "0-201-63361-2", "Design")
    carte_copie = carte_originala.clone()
    carte_copie._titlu = "Design Patterns - Ediție Revizuită"
    carte_copie._isbn = "NEW-ISBN-2025"

    print("Originală:", carte_originala.obtine_informatii())
    print("Copie modificată:", carte_copie.obtine_informatii())
    print("Sunt aceeași instanță:", carte_originala is carte_copie)

    linie_separator()


def demo_laborator_4():
    """Demonstrație pentru Adapter, Composite și Facade."""
    print("=== LABORATOR 4 - ADAPTER, COMPOSITE, FACADE ===\n")

    print("Test Adapter:")
    carte_externa = CarteExternaAPI(
        book_title="Artificial Intelligence: A Modern Approach",
        book_author="Stuart Russell și Peter Norvig",
        code="978-0134610993",
        category="Inteligență Artificială"
    )

    adapter = CarteExternaAdapter(carte_externa)
    carte_adaptata = adapter.transforma_in_carte()

    print("Carte externă transformată în carte internă:")
    print(carte_adaptata.obtine_informatii())
    print()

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

    print("Test Facade:")
    biblioteca = Biblioteca()
    facade = BibliotecaFacade(biblioteca)

    membru = Membru("Andrei", "andrei@example.com", "M002")
    carte_facade = Carte("Refactoring", "Martin Fowler", "978-0201485677", "Programare")

    print(facade.inregistreaza_membru(membru))
    print(facade.inregistreaza_carte(carte_facade))
    print(facade.imprumuta_carte_simplu(membru, "978-0201485677"))

    linie_separator()


def demo_laborator_5():
    """Demonstrație pentru Flyweight, Decorator, Bridge și Proxy."""
    print("=== LABORATOR 5 - FLYWEIGHT, DECORATOR, BRIDGE, PROXY ===\n")

    print("Test Flyweight:")
    detalii_clean_code = FabricaFlyweightCarte.obtine_detalii(
        "Clean Code",
        "Robert C. Martin",
        "Programare"
    )

    exemplar1 = ExemplarCarte("EX001", "978-0132350884", detalii_clean_code)
    exemplar2 = ExemplarCarte("EX002", "978-0132350884", detalii_clean_code)
    exemplar3 = ExemplarCarte("EX003", "978-0132350884", detalii_clean_code)

    print(exemplar1.afiseaza())
    print(exemplar2.afiseaza())
    print(exemplar3.afiseaza())
    print("Număr obiecte Flyweight create:", FabricaFlyweightCarte.numar_obiecte_create())
    print("Exemplarele folosesc aceleași detalii:", exemplar1.detalii is exemplar2.detalii)
    print()

    print("Test Decorator:")
    notificare = NotificareSimpla()
    notificare = NotificareEmailDecorator(notificare)
    notificare = NotificareSMSDecorator(notificare)
    notificare = NotificarePushDecorator(notificare)

    print(notificare.trimite("Cartea rezervată este acum disponibilă."))
    print()

    print("Test Bridge:")
    platforma_web = PlatformaWeb()
    platforma_mobil = PlatformaMobil()

    carte_web = ContinutCarte("Design Patterns", "Gang of Four", platforma_web)
    revista_mobil = ContinutRevista("Revista IT", 42, platforma_mobil)

    print(carte_web.prezinta())
    print(revista_mobil.prezinta())
    print()

    print("Test Proxy:")
    membru_standard = Membru("Ion", "ion@example.com", "M003", este_premium=False)
    membru_premium = Membru("Maria", "maria@example.com", "M004", este_premium=True)

    carte_digitala = CarteDigitalaReala(
        "Python Avansat",
        "Conținut complet al cărții digitale..."
    )

    proxy = ProxyCarteDigitala(carte_digitala)

    print(proxy.citeste(membru_standard))
    print(proxy.citeste(membru_premium))

    linie_separator()


def demo_laborator_6():
    """Demonstrație pentru Strategy, Observer, Command, Memento și Iterator."""
    print("=== LABORATOR 6 - STRATEGY, OBSERVER, COMMAND, MEMENTO, ITERATOR ===\n")

    print("Test Strategy:")
    carti = [
        Carte("Python Crash Course", "Eric Matthes", "978-1593279288", "Programare"),
        Carte("Clean Code", "Robert C. Martin", "978-0132350884", "Programare"),
        Carte("Harry Potter", "J.K. Rowling", "978-0747532743", "Ficțiune")
    ]

    motor_cautare = MotorCautareBiblioteca(CautareDupaTitlu())
    rezultate = motor_cautare.cauta(carti, "python")

    print("Căutare după titlu:")
    for carte in rezultate:
        print(carte.obtine_informatii())

    motor_cautare.seteaza_strategie(CautareDupaAutor())
    rezultate = motor_cautare.cauta(carti, "martin")

    print("\nCăutare după autor:")
    for carte in rezultate:
        print(carte.obtine_informatii())

    motor_cautare.seteaza_strategie(CautareDupaGen())
    rezultate = motor_cautare.cauta(carti, "programare")

    print("\nCăutare după gen:")
    for carte in rezultate:
        print(carte.obtine_informatii())
    print()

    print("Test Observer:")
    subiect = SubiectCarteDisponibila("Clean Code")
    observator1 = MembruObservator("Stefan")
    observator2 = MembruObservator("Andrei")

    subiect.adauga_observator(observator1)
    subiect.adauga_observator(observator2)
    subiect.carte_devine_disponibila()
    print()

    print("Test Command:")
    membru = Membru("Maria", "maria@example.com", "M006")
    carte_command = Carte("Refactoring", "Martin Fowler", "978-0201485677", "Programare")

    manager = ManagerComenzi()

    comanda_imprumut = ComandaImprumutaCarte(membru, carte_command)
    print(manager.executa_comanda(comanda_imprumut))
    print(carte_command.obtine_informatii())
    print(manager.undo_ultima_comanda())
    print(carte_command.obtine_informatii())

    comanda_imprumut_2 = ComandaImprumutaCarte(membru, carte_command)
    print(manager.executa_comanda(comanda_imprumut_2))

    comanda_returnare = ComandaReturneazaCarte(membru, carte_command)
    print(manager.executa_comanda(comanda_returnare))
    print()

    print("Test Memento:")
    biblioteca_originator = BibliotecaOriginator()
    istoric = IstoricBiblioteca()

    biblioteca_originator.adauga_carte(Carte("Carte 1", "Autor 1", "ISBN-1", "Test"))
    biblioteca_originator.adauga_carte(Carte("Carte 2", "Autor 2", "ISBN-2", "Test"))

    istoric.salveaza(biblioteca_originator.salveaza_stare())

    biblioteca_originator.adauga_carte(Carte("Carte 3", "Autor 3", "ISBN-3", "Test"))

    print("Stare după adăugarea cărții 3:")
    print(biblioteca_originator.afiseaza_carti())

    stare_anterioara = istoric.undo()
    if stare_anterioara:
        biblioteca_originator.restaureaza_stare(stare_anterioara)

    print("\nStare după restaurare:")
    print(biblioteca_originator.afiseaza_carti())
    print()

    print("Test Iterator:")
    colectie = ColectieCarti()
    colectie.adauga_carte(Carte("Carte Iterator 1", "Autor A", "IT-1", "Demo"))
    colectie.adauga_carte(Carte("Carte Iterator 2", "Autor B", "IT-2", "Demo"))
    colectie.adauga_carte(Carte("Carte Iterator 3", "Autor C", "IT-3", "Demo"))

    for carte in colectie:
        print(carte.obtine_informatii())

    linie_separator()


def demo_laborator_7():
    """Demonstrație pentru Chain of Responsibility, State, Mediator, Template Method și Visitor."""
    print("=== LABORATOR 7 - CHAIN, STATE, MEDIATOR, TEMPLATE METHOD, VISITOR ===\n")

    print("Test Chain of Responsibility:")
    bibliotecar = BibliotecarHandler()
    manager = ManagerBibliotecaHandler()
    admin = AdministratorHandler()

    bibliotecar.seteaza_urmatorul(manager).seteaza_urmatorul(admin)

    cerere_simpla = CerereImprumut("Stefan", "Clean Code", 1)
    cerere_medie = CerereImprumut("Andrei", "Design Patterns", 2)
    cerere_speciala = CerereImprumut("Maria", "Carte rară", 3)

    print(bibliotecar.proceseaza(cerere_simpla))
    print(bibliotecar.proceseaza(cerere_medie))
    print(bibliotecar.proceseaza(cerere_speciala))
    print()

    print("Test State:")
    carte_state = CarteCuStare("Python Avansat")

    print("Stare inițială:", carte_state.stare_curenta())
    print(carte_state.imprumuta())
    print("Stare curentă:", carte_state.stare_curenta())
    print(carte_state.rezerva())
    print("Stare curentă:", carte_state.stare_curenta())
    print(carte_state.returneaza())
    print("Stare curentă:", carte_state.stare_curenta())
    print()

    print("Test Mediator:")
    mediator = BibliotecaMediatorConcret()

    membru = MembruMediator("Membru Stefan")
    bibliotecar_m = BibliotecarMediator("Bibliotecar Ana")
    notificari = ServiciuNotificariMediator("Serviciu Notificări")

    mediator.inregistreaza(membru)
    mediator.inregistreaza(bibliotecar_m)
    mediator.inregistreaza(notificari)

    print(membru.trimite_mesaj("Bibliotecar Ana", "Vreau să rezerv o carte."))
    print(bibliotecar_m.trimite_mesaj("Serviciu Notificări", "Trimite confirmare pentru rezervare."))
    print(notificari.trimite_mesaj("Membru Stefan", "Rezervarea a fost confirmată."))
    print()

    print("Test Template Method:")
    raport_carti = RaportCarti(120)
    raport_membri = RaportMembri(45)
    raport_imprumuturi = RaportImprumuturi(17)

    print(raport_carti.genereaza_raport())
    print()
    print(raport_membri.genereaza_raport())
    print()
    print(raport_imprumuturi.genereaza_raport())
    print()

    print("Test Visitor:")
    elemente = [
        CarteExportabila("Clean Code", "Robert C. Martin", "978-0132350884"),
        MembruExportabil("Stefan", "stefan@example.com")
    ]

    csv_visitor = ExportCSVVisitor()
    json_visitor = ExportJSONVisitor()
    xml_visitor = ExportXMLVisitor()

    print("Export CSV:")
    for element in elemente:
        print(element.accepta(csv_visitor))

    print("\nExport JSON:")
    for element in elemente:
        print(element.accepta(json_visitor))

    print("\nExport XML:")
    for element in elemente:
        print(element.accepta(xml_visitor))

    linie_separator()


def demo_extra():
    """Demonstrație extra pentru codul vechi: Template Method și Decorator pe Carte."""
    print("=== DEMO EXTRA - TEMPLATE METHOD VECHI + DECORATOR PE CARTE ===\n")

    print("Test Template Method vechi:")
    proces = ProcesImprumutStandard()
    membru = Membru("Stefan", "stefan@example.com", "M001")
    carte = Carte("Test Template", "Autor Test", "ISBN-TM")
    rezultat = proces.proces_imprumut(membru, carte)
    print(rezultat)
    print()

    print("Test Decorator pe Carte:")
    carte_base = Carte("Carte Normală", "Autor", "ISBN-DEC")
    carte_autograf = CarteCuAutograf(carte_base)
    carte_editie = CarteEditieLimitata(carte_autograf)
    print("Carte decorată:", carte_editie.obtine_informatii())

    linie_separator()


def ruleaza_toate_demo_urile():
    """Rulează toate demonstrațiile proiectului."""
    demo_laborator_1()
    demo_laborator_2()
    demo_laborator_3()
    demo_laborator_4()
    demo_laborator_5()
    demo_laborator_6()
    demo_laborator_7()
    demo_extra()


def afiseaza_meniu():
    """Afișează meniul principal al aplicației."""
    print("==============================================")
    print(" SISTEM DE MANAGEMENT PENTRU BIBLIOTECĂ ONLINE")
    print("==============================================")
    print("1. Demonstrație Laborator 1 - OOP și SOLID")
    print("2. Demonstrație Laborator 2 - Factory Method și Abstract Factory")
    print("3. Demonstrație Laborator 3 - Builder, Prototype și Singleton")
    print("4. Demonstrație Laborator 4 - Adapter, Composite și Facade")
    print("5. Demonstrație Laborator 5 - Flyweight, Decorator, Bridge și Proxy")
    print("6. Demonstrație Laborator 6 - Strategy, Observer, Command, Memento și Iterator")
    print("7. Demonstrație Laborator 7 - Chain, State, Mediator, Template Method și Visitor")
    print("8. Demonstrație extra - cod deja existent")
    print("0. Rulează toate demonstrațiile")
    print("q. Ieșire")
    print("==============================================")


def main():
    """Punctul principal de pornire al aplicației."""
    optiuni = {
        "1": demo_laborator_1,
        "2": demo_laborator_2,
        "3": demo_laborator_3,
        "4": demo_laborator_4,
        "5": demo_laborator_5,
        "6": demo_laborator_6,
        "7": demo_laborator_7,
        "8": demo_extra,
        "0": ruleaza_toate_demo_urile
    }

    while True:
        afiseaza_meniu()
        alegere = input("Alege o opțiune: ").strip().lower()

        if alegere == "q":
            print("Aplicația s-a închis.")
            break

        functie_demo = optiuni.get(alegere)

        if functie_demo:
            print()
            functie_demo()
            input("Apasă Enter pentru a reveni la meniu...")
            print()
        else:
            print("Opțiune invalidă. Încearcă din nou.\n")


if __name__ == "__main__":
    main()