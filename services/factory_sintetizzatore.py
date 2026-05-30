import os

from config.impostazioni import ImpostazioniSintesi
from services.sintetizzatore_base import Sintetizzatore
from services.sintetizzatore_deterministico import SintetizzatoreDeterministico
from services.sintetizzatore_provider_openai import SintetizzatoreProviderOpenAI

def crea_sintetizzatore(impostazioni: ImpostazioniSintesi) -> Sintetizzatore:
    # seleziona il sintetizzatore in base alla modalità

    modalita = (impostazioni.modalita or "").strip().lower()

    if modalita == "provider":
        if not impostazioni.provider_abilitato:
            return SintetizzatoreDeterministico()
        # credenziali SOLO da env
        api_key = os.getenv("OPEN_API_KEY")
        return SintetizzatoreProviderOpenAI(api_key=api_key)
    
    # default
    return SintetizzatoreDeterministico()