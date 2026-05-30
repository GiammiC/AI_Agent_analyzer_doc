from services.sintetizzatore_base import Sintetizzatore
from providers.prompt_template import costruisci_prompt_generico

class SintetizzatoreProviderOpenAI(Sintetizzatore):
    """
    Sintetizzatore basato su provider LLM (es. OpenAI).
    NOTA: integrazione volutamente disattivata per evitare costi e dipendenze esterne.
    """

    def __init__(self, api_key: str | None = None, modello: str = "gpt-4.1"):
        self.api_key = api_key
        self.modello = modello

    def sintetizza(self, testo: str, titolo: str | None = None) -> str:
        # Costruzione del prompt (già pronta, ma NON usata)
        prompt = costruisci_prompt_generico(testo, titolo)

        raise RuntimeError(
            "Modalità provider disattivata.\n"
            "Il prompt è già definito, ma la chiamata al provider LLM "
            "è volutamente disabilitata per evitare costi.\n\n"
            "Prompt generato (anteprima):\n"
            f"{prompt[:500]}..."
        )
