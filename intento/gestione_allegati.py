from typing import List, Dict
from core.contesto import ContestoConversazione
from core.modelli import AllegatoChat

class ErroreAllegatiNonValidi(Exception):
    pass

def gestisci_allegati(
        contesto: ContestoConversazione,
        allegati: List[AllegatoChat],
        formati_supportati: List[str]
) -> Dict:
    # equivalente al comportamete: 'l'utente allega uno o più file

    if not allegati:
        contesto.intento_corrente = "attesa_file"
        raise ErroreAllegatiNonValidi(
            "Non ho ricevuto alcun file. Allega uno o più documenti per procedere."
        )
    
    # normalizzo i formati supportati
    formati_ok = {fmt.lower().strip() for fmt in formati_supportati}

    file_validi: list[AllegatoChat] = []
    file_scartati: list[str] = []

    for allegato in allegati:
        if allegato.estensione in formati_ok:
            file_validi.append(allegato)
        else:
            file_scartati.append(allegato.nome_file)
    
    if not file_validi:
        contesto.intento_corrente = "attesa_file"
        elenco = ", ".join(file_scartati) if file_scartati else "file sconosciuti"
        raise ErroreAllegatiNonValidi(
            f"Ho ricevuto file non supportati ({elenco})"
            f"Formati accettati: {', '.join(sorted(formati_ok))}."
        )
    
    # aggiornamento stato: abbiamo file
    contesto.intento_corrente = "file caricati"
    contesto.metadati["numero_file"] = len(file_validi)
    contesto.metadati["file_scartati"] = file_scartati

    # estrazione testo
    testi = []
    riepilogo = []

    for allegato in file_validi:
        if allegato.estensione == ".txt":
            testo = estrai_testo_da_txt(allegato.contenuto_bytes)
        elif allegato.estensione == ".pdf":
            testo = ""
        elif allegato.estensione == ".docx":
            testo = ""
        
        testi.append(testo)
        riepilogo.append({
            "nome_file": allegato.nome_file,
            "estensione": allegato.estensione,
            "lunghezza_testo": len(testo)
        })
    
    testo_estratto = "\n\n".join(testi).strip()

    return {
        "testo_estratto": testo_estratto,
        "riepilogo_file": riepilogo
    }

def estrai_testo_da_txt(contenuto_bytes:bytes) -> str:
    # estrazione robusta file .txt
    try:
        return contenuto_bytes.decode("utf-8")
    except UnicodeDecodeError:
        return contenuto_bytes.decode("latin-1", errors="replace")