from abc import ABC, abstractmethod

class ParserDocumento(ABC):
    # Interfaccia base per l'estrazione del testo da un documento.

    @abstractmethod
    def estrai_testo(self, contenuto_bytes: bytes) -> str:
        pass