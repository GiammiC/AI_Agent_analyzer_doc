from dataclasses import dataclass

@dataclass
class AllegatoChat:
    # File allegato alla chat
    nome_file: str
    contenuto_bytes: bytes

    @property
    def estensione(self) -> str:
       nome = self.nome_file.lower().strip()
       if "." not in nome:
           return ""
       return "." + nome.split(".")[-1]
        