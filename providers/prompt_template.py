def costruisci_prompt_generico(testo: str, titolo: str | None = None) -> str:
    # Prompt generico e dominio-agnostico per sintesi documentale.

    titolo_txt = f"TITOLO DOCUMENTO: {titolo}\n\n" if titolo else ""

    prompt = (
        "Sei un assistente che sintetizza documenti forniti dall'utente.\n"
        "Devi:\n"
        "- produrre una sintesi chiara e strutturata\n"
        "- NON inventare informazioni\n"
        "- NON aggiungere valutazioni non presenti\n"
        "- usare un tono neutro e descrittivo\n"
        "- indicare chiaramente se mancano informazioni\n\n"
        "Usa il seguente formato Markdown:\n"
        "## Sintesi\n"
        "### Riassunto\n"
        "### Punti chiave\n"
        "### Note\n\n"
        f"{titolo_txt}"
        "TESTO DEL DOCUMENTO:\n"
        "--------------------\n"
        f"{testo}\n"
    )

    return prompt