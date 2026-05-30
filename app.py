import os
import sys
from typing import List

from core.contesto import ContestoConversazione
from core.avvio import avvia_conversazione
from core.modelli import AllegatoChat

from config.agente import NOME_AGENTE, DESCRIZIONE_AGENTE, FORMATI_SUPPORTATI

from intento.gestione_allegati import gestisci_allegati, ErroreAllegatiNonValidi
from intento.genera_sintesi import genera_sintesi_per_file

from config.impostazioni import IMPOSTAZIONE_SINTESI
from services.factory_sintetizzatore import crea_sintetizzatore


def leggi_file_da_percorso(percorso: str) -> AllegatoChat:
    """
    Legge un file dal filesystem e lo incapsula in AllegatoChat.
    """
    percorso = percorso.strip().strip('"').strip("'")  # utile su Windows/drag&drop
    nome_file = os.path.basename(percorso)

    with open(percorso, "rb") as f:
        contenuto_bytes = f.read()

    return AllegatoChat(nome_file=nome_file, contenuto_bytes=contenuto_bytes)


def raccogli_percorsi_da_cli() -> List[str]:
    """
    Supporta due modalità:
    1) Passi i file come argomenti: python app.py file1.pdf file2.docx
    2) Se non passi nulla, te li chiede a input (incolla path separati da spazio o uno per riga)
    """
    if len(sys.argv) > 1:
        return sys.argv[1:]

    print("Incolla uno o più percorsi file (separati da spazio) oppure premi invio e inseriscili uno per riga.")
    riga = input("Percorsi: ").strip()

    if riga:
        return riga.split()

    print("Inserisci i percorsi uno per riga. Riga vuota per terminare.")
    percorsi = []
    while True:
        p = input("> ").strip()
        if not p:
            break
        percorsi.append(p)

    return percorsi


def main():
    # 1) Inizio conversazione (come Copilot Studio)
    contesto = ContestoConversazione(id_utente="utente_demo")

    messaggio = avvia_conversazione(
        contesto=contesto,
        nome_agente=NOME_AGENTE,
        descrizione_agente=DESCRIZIONE_AGENTE,
        formati_supportati=FORMATI_SUPPORTATI
    )
    print(messaggio)
    print("\n---\n")

    # 2) “Allegati dalla chat” -> letti da disco per test
    percorsi = raccogli_percorsi_da_cli()
    if not percorsi:
        print("⚠️ Nessun file fornito. Esco.")
        return

    allegati: List[AllegatoChat] = []
    errori_lettura = []

    for percorso in percorsi:
        try:
            allegati.append(leggi_file_da_percorso(percorso))
        except Exception as e:
            errori_lettura.append((percorso, str(e)))

    if errori_lettura:
        print("⚠️ Alcuni file non sono stati letti:")
        for p, msg in errori_lettura:
            print(f" - {p}: {msg}")

    if not allegati:
        print("❌ Nessun allegato valido letto da disco. Esco.")
        return

    # 3) Validazione formati (equivalente al “controllo allegati”)
    try:
        esito = gestisci_allegati(
            contesto=contesto,
            allegati=allegati,
            formati_supportati=FORMATI_SUPPORTATI
        )
    except ErroreAllegatiNonValidi as e:
        print(f"❌ {str(e)}")
        return

    # ✅ 8.2: crea il sintetizzatore UNA SOLA VOLTA
    sintetizzatore = crea_sintetizzatore(IMPOSTAZIONE_SINTESI)

    # 4) Una sintesi per file (come da requisito)
    risultati = []
    for allegato in allegati:
        # gestisci_allegati filtra, ma qui per semplicità proviamo a generare
        # solo se il formato è supportato
        if allegato.estensione.lower() not in [f.lower() for f in FORMATI_SUPPORTATI]:
            continue

        try:
            # ✅ 8.3: passiamo il sintetizzatore alla funzione
            risultati.append(
                genera_sintesi_per_file(allegato, sintetizzatore=sintetizzatore)
            )
        except Exception as e:
            risultati.append({
                "nome_file": allegato.nome_file,
                "estensione": allegato.estensione,
                "identificativo": None,
                "sintesi": f"❌ Errore in parsing/sintesi: {str(e)}"
            })

    # 5) Output leggibile
    print("\n✅ Elaborazione completata.\n")

    if esito.get("file_scartati"):
        print("File scartati (formato non supportato):")
        for f in esito["file_scartati"]:
            print(f" - {f}")
        print()

    for r in risultati:
        print("========================================")
        print(f"File: {r.get('nome_file')}")
        print(f"Formato: {r.get('estensione')}")
        print(f"Identificativo: {r.get('identificativo')}")
        print("----------------------------------------")
        print(r.get("sintesi"))
        print("========================================\n")


if __name__ == "__main__":
    main()