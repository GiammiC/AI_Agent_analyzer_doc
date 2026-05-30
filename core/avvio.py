from core.contesto import ContestoConversazione
from typing import List

def avvia_conversazione(
        contesto: ContestoConversazione,
        nome_agente: str,
        descrizione_agente: str,
        formati_supportati: List[str]
        ) -> str:
    
    # equivalente all'argomento 'Inizio conversazione'

    # (1) reset della variabili Globali
    contesto.resetta()

    # (2) costruzione messaggio iniziale
    elenco_formati = "\n".join(f"- {fmt}" for fmt in formati_supportati)

    # messaggio di benvenuto
    messaggio_benvenuto = (
        f"Ciao, sono **{nome_agente}**, un assistente virtuale.\n\n"
        f"{descrizione_agente}\n\n"
        "Puoi allegare uno o più file nei seguenti formati:\n"
        f"{elenco_formati}\n\n"
        "Dopo il caricamento procederò con l’analisi del contenuto "
        "e la creazione della sintesi."
    )

    return messaggio_benvenuto