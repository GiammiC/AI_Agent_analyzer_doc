import re
from typing import Optional

REGEX_CF = r"\b[A-Z]{6}[0-9]{2}[A-Z][0-9]{2}[A-Z][0-9]{3}[A-Z]\b"
REGEX_NDG = r"\bNDG[_\- ]?[0-9]{5,12}\b"

def estrai_identificativo(
        testo_documento: str,
        nome_file: str
) -> Optional[str]:
    
    candidati = []

    candidati += re.findall(REGEX_CF, testo_documento.upper())
    candidati += re.findall(REGEX_NDG, testo_documento.upper())

    if candidati:
        return candidati[0]
    
    candidati += re.findall(REGEX_CF, nome_file.upper())
    candidati += re.findall(REGEX_NDG, nome_file.upper())

    if candidati:
        return candidati[0]
    
    return None