from abc import ABC, abstractmethod

class Sintetizzatore(ABC):
    # trasformazione da testo a sintesi.

    @abstractmethod
    def sintetizza(self, testo: str, titolo: str | None = None) -> str:
        raise NotImplementedError