from parsers.base import ParserDocumento

class ParserTXT(ParserDocumento):

    def estrai_testo(self, contenuto_bytes: bytes) -> str:
        try:
            return contenuto_bytes.decode("utf-8")
        except UnicodeDecodeError:
            return contenuto_bytes.decode("latin-1", errors="replace")
