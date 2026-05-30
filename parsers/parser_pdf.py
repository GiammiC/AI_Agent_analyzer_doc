from parsers.base import ParserDocumento
from PyPDF2 import PdfReader
import io

class ParserPDF(ParserDocumento):

    def estrai_testo(self, contenuto_bytes: bytes) -> str:
        reader = PdfReader(io.BytesIO(contenuto_bytes))
        testi_pagine = []

        for pagina in reader.pages:
            testo = pagina.extract_text()
            if testo:
                testi_pagine.append(testo)
        
        return "\n".join(testi_pagine)