from dataclasses import dataclass

@dataclass(frozen = True)
class ImpostazioniSintesi:
    # impostazioni globali per la generazione della sintesi.

    # modalità possibili: "deterministica" | "provider"
    modalita: str = "deterministica"

    # sicurezza: il provider è disattivato di default
    provider_abilitato: bool = False

    # placeholder: eventuale nome provider
    provider_nome: str = "openai"

IMPOSTAZIONE_SINTESI = ImpostazioniSintesi()