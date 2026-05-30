from dataclasses import dataclass, field
from typing import Optional, Dict

@dataclass
class ContestoConversazione:
    # Variabile Globale
    id_utente: str

    # in quale parte dell'agente ci troviamo
    intento_corrente: Optional[str] = None
    tipo_file_caricato: Optional[str] = None
    nome_file_caricato: Optional[str] = None

    metadati: Dict = field(default_factory=dict)

    def resetta(self):
        # equivalente a "Cancella variabili Globali"
        self.intento_corrente = None
        self.tipo_file_caricato = None
        self.nome_file_caricato = None
        self.metadati.clear()
