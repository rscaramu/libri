# Disegnare con Python — gli script del libro

Listati del manuale *Disegnare con Python. Dalla prima linea alla tavola tecnica*
di Roberto Scaramuzzino. Ogni file ha il nome indicato nella didascalia del
listato corrispondente ed è identico al testo stampato.

## Che cosa serve

    python -m pip install matplotlib pillow

Python 3.10 o successivo. `turtle` e `random` sono già compresi in Python;
NumPy viene installata insieme a Matplotlib.

## Come si usano

Apri il terminale nella cartella del capitolo ed esegui lo script:

    cd cap02
    python quadrato.py

Il risultato è salvato nella stessa cartella, di solito come `figura.png`
(`figura.svg` per le schede 7.1 e 7.2, `animazione.gif` nel capitolo 10).
Tutti gli script usano lo stesso nome di file: rinomina la figura se vuoi
conservarla prima di eseguirne un altro.

Gli script del capitolo 2 aprono la finestra di turtle e non salvano file.
Gli script dei capitoli 10 e 11 si importano tra loro: eseguili dalla loro
cartella senza spostare i singoli file.

## Contenuto

| Cartella | Capitolo |
|---|---|
| cap01 | Ambiente e coordinate |
| cap02 | Disegnare tracciando: turtle |
| cap03 | Primitive geometriche con Pillow |
| cap04 | Disegno tecnico e precisione con Matplotlib |
| cap05 | Curve: dalle formule al tratto |
| cap06 | Trasformazioni e simmetrie |
| cap07 | Grafica vettoriale per stampa e plotter |
| cap08 | Disegno generativo e variazioni automatiche |
| cap09 | Arte generativa |
| cap10 | Dalle figure statiche all'animazione |
| cap11 | Progetto finale: una tavola completa |

I listati possono essere liberamente eseguiti, modificati e riutilizzati nei
propri lavori. Il codice è fornito a scopo didattico, senza garanzie.
