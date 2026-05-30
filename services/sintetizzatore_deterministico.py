import re
from collections import Counter
from services.sintetizzatore_base import Sintetizzatore


class SintetizzatoreDeterministico(Sintetizzatore):
    """
    Sintetizzatore deterministico strutturato e generale.
    Non inventa contenuti: seleziona e organizza frasi esistenti.
    """

    def __init__(self, max_punti: int = 6, max_estratti: int = 3):
        self.max_punti = max_punti
        self.max_estratti = max_estratti

    def sintetizza(self, testo: str, titolo: str | None = None) -> str:
        testo = pulisci_testo(testo)
        frasi = estrai_frasi(testo)

        if not frasi:
            return "Documento vuoto o non leggibile."

        keywords = estrai_parole_chiave(frasi, limite=5)
        frasi_selezionate = seleziona_frasi_diverse(frasi, keywords)

        riassunto = (
            "Dal documento analizzato emergono principalmente i seguenti temi: "
            + ", ".join(keywords)
            + "."
        )

        punti = frasi_selezionate[: self.max_punti]
        estratti = frasi_selezionate[: self.max_estratti]

        titolo_md = f"## Sintesi — {titolo}\n\n" if titolo else "## Sintesi\n\n"

        output = titolo_md
        output += "### Riassunto\n"
        output += riassunto + "\n\n"

        output += "### Punti chiave\n"
        for p in punti:
            output += f"- {p}\n"

        output += "\n### Estratti rilevanti (verbatim)\n"
        for e in estratti:
            output += f'> "{e}"\n'

        output += (
            "\n### Nota metodologica\n"
            "La sintesi è stata generata tramite un algoritmo deterministico estrattivo "
            "e non introduce informazioni non presenti nel documento originale."
        )

        return output


# ---------------- Funzioni di supporto ---------------- #

def pulisci_testo(testo: str) -> str:
    testo = testo.replace("\r", "\n")
    testo = re.sub(r"\n{2,}", "\n", testo)
    testo = re.sub(r"[ \t]{2,}", " ", testo)
    return testo.strip()


def estrai_frasi(testo: str) -> list[str]:
    parti = re.split(r"(?<=[.!?])\s+", testo)
    return [p.strip() for p in parti if len(p.strip()) > 40]


def tokenizza(testo: str) -> list[str]:
    parole = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9_]+", testo.lower())
    stop = {
        "il", "lo", "la", "i", "gli", "le", "un", "uno", "una",
        "e", "o", "ma", "per", "con", "su", "da", "di", "del", "della",
        "che", "a", "in", "non", "si", "nei", "nelle", "nel", "alla", "alle"
    }
    return [p for p in parole if p not in stop and len(p) > 3]


def estrai_parole_chiave(frasi: list[str], limite: int) -> list[str]:
    tutte = []
    for f in frasi:
        tutte.extend(tokenizza(f))
    frequenze = Counter(tutte)
    return [p for p, _ in frequenze.most_common(limite)]


def seleziona_frasi_diverse(frasi: list[str], keywords: list[str]) -> list[str]:
    selezionate = []
    viste = set()

    for f in frasi:
        tokens = set(tokenizza(f))
        chiave = tuple(sorted(tokens & set(keywords)))
        if chiave and chiave not in viste:
            selezionate.append(f)
            viste.add(chiave)

    return selezionate