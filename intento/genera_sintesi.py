from typing import Dict

from core.modelli import AllegatoChat
from core.identificativi import estrai_identificativo

from parsers.parser_txt import ParserTXT
from parsers.parser_pdf import ParserPDF
from parsers.parser_docx import ParserDOCX

from services.sintetizzatore_base import Sintetizzatore

def genera_sintesi_per_file(allegato: AllegatoChat, sintetizzatore: Sintetizzatore) -> Dict:
    # genera una sintesi indipendente per un singolo file.

    # Selezione parser

    est = allegato.estensione.lower()

    if est == ".txt":
        parser = ParserTXT()
    elif est == ".pdf":
        parser = ParserPDF()
    elif est == ".docx":
        parser = ParserDOCX()
    else:
        raise ValueError(f"Formato non supportato: {allegato.estensione}")

    # Estrazione testo
    testo = parser.estrai_testo(allegato.contenuto_bytes)

    # Identificativo (NDG / CF)
    identificativo = estrai_identificativo(
        testo_documento=testo,
        nome_file=allegato.nome_file
    )

    # Placeholder sintesi (qui in seguito userai LLM)
    sintesi = sintetizzatore.sintetizza(testo, titolo=allegato.nome_file)

    return {
        "nome_file": allegato.nome_file,
        "estensione": allegato.estensione,
        "identificativo": identificativo,
        "sintesi": sintesi
    }


# def costruisci_sintesi_base(testo: str) -> str:
#    # intesi provvisoria, deterministica.
#    
#    righe = [r.strip() for r in testo.splitlines() if r.strip()]
#
#    if not righe:
#        return "Documento vuoto o non leggibile."
#
#    anteprima = righe[:5]
#
#    return (
#        "Sintesi preliminare del documento:\n\n"
#        + " ".join(anteprima)
#        + "\n\n[La sintesi completa verrà generata dal modello linguistico.]"
#    )