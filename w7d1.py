#Scrivi una funzione che data in ingresso una lista A 
#contenente n parole, 
#restituisca in output una lista B di interi 
# che rappresentano la lunghezza delle parole contenute in A.
#inizializziamo la lista A con alcune parole
a = ["ciao, come va?", "tutto bene, grazie!"]
##creiamo la lista B che conterrà le lunghezze delle parole
b = [len(x) for x in a]
#creiamo una storta di dizionario che ha come chiave la parola e come valore la sua lunghezza
b = []
for parola in a:
    lunghezza = len(parola)
    b.append(lunghezza)

    b = [
        {
        'parola': parola, 
        'len': len(parola)
        } 
        for parola in a
    ]
    #stampa le parole e le loro lunghezze
for elemento in b:
    print(f"La parola '{elemento['parola']}' è di lunghezza {elemento ['len']}.")
