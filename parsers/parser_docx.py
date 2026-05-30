from parsers.base import ParserDocumento
from docx import Document
import io

class ParserDOCX(ParserDocumento):

    def estrai_testo(self, contenuto_bytes: bytes) -> str:
        documento = Document(io.BytesIO(contenuto_bytes))
        paragrafi = [p.text for p in documento.paragraphs if p.text.strip()]
        return "\n".join(paragrafi)