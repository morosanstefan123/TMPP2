# models/visitor.py
from abc import ABC, abstractmethod


class ElementExportabil(ABC):
    @abstractmethod
    def accepta(self, visitor) -> str:
        pass


class CarteExportabila(ElementExportabil):
    def __init__(self, titlu: str, autor: str, isbn: str):
        self.titlu = titlu
        self.autor = autor
        self.isbn = isbn

    def accepta(self, visitor) -> str:
        return visitor.viziteaza_carte(self)


class MembruExportabil(ElementExportabil):
    def __init__(self, nume: str, email: str):
        self.nume = nume
        self.email = email

    def accepta(self, visitor) -> str:
        return visitor.viziteaza_membru(self)


class VisitorExport(ABC):
    @abstractmethod
    def viziteaza_carte(self, carte: CarteExportabila) -> str:
        pass

    @abstractmethod
    def viziteaza_membru(self, membru: MembruExportabil) -> str:
        pass


class ExportCSVVisitor(VisitorExport):
    def viziteaza_carte(self, carte: CarteExportabila) -> str:
        return f"CARTE,{carte.titlu},{carte.autor},{carte.isbn}"

    def viziteaza_membru(self, membru: MembruExportabil) -> str:
        return f"MEMBRU,{membru.nume},{membru.email}"


class ExportJSONVisitor(VisitorExport):
    def viziteaza_carte(self, carte: CarteExportabila) -> str:
        return (
            "{"
            f'"tip": "carte", "titlu": "{carte.titlu}", '
            f'"autor": "{carte.autor}", "isbn": "{carte.isbn}"'
            "}"
        )

    def viziteaza_membru(self, membru: MembruExportabil) -> str:
        return (
            "{"
            f'"tip": "membru", "nume": "{membru.nume}", '
            f'"email": "{membru.email}"'
            "}"
        )


class ExportXMLVisitor(VisitorExport):
    def viziteaza_carte(self, carte: CarteExportabila) -> str:
        return (
            f"<carte><titlu>{carte.titlu}</titlu>"
            f"<autor>{carte.autor}</autor>"
            f"<isbn>{carte.isbn}</isbn></carte>"
        )

    def viziteaza_membru(self, membru: MembruExportabil) -> str:
        return (
            f"<membru><nume>{membru.nume}</nume>"
            f"<email>{membru.email}</email></membru>"
        )