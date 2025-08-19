# Scrivi una funzione generatrice di password. 
# La funzione deve generare una stringa alfanumerica di 8 caratteri qualora 
# l'utente voglia una password semplice, o di 20 caratteri ascii qualora 
# desideri una password più complicata.
#importiamo le librerie necessarie
import string
import random
#definiamo i caratteri che vogliamo usare per generare le password
ALFANUMERICI = string.ascii_lowercase + string.ascii_uppercase +string.digits
TUTTI_ASCII  = ALFANUMERICI + string.punctuation

#definiamo la funzione che genera la password
## la funzione prende in input la lunghezza della password e il charset di caratteri da usare
def generate_password(lenght:int, charset:str) -> str:
    password = []
    #creiamo un ciclo che va da 0 alla lunghezza della password
    #in ogni iterazione scegliamo un carattere casuale dal charset e lo aggiungiamo alla lista password
    for i in range(0, lenght):
        letter = random.choice(charset)
        password.append(letter)

    #alla fine della funzione uniamo i caratteri della lista password in una stringa e la restituiamo

    return ''.join(password)

#chiediamo all'utente se vuole una password semplice o complessa
#in base alla scelta dell'utente generiamo la password con la funzione generate_password
scelta = input("Vuoi una password Complessa o semplice? C/S: ")
#controlliamo la scelta dell'utente e generiamo la password di conseguenza
# se l'utente sceglie "c" generiamo una password complessa, altrimenti generiamo una password semplice
if scelta.lower() == "c":
    password = generate_password(20, TUTTI_ASCII)
 # se l'utente sceglie "s" generiamo una password semplice
elif scelta.lower() == "s":
    password = generate_password(8, ALFANUMERICI)
# se l'utente non sceglie nessuna delle due opzioni, generiamo una password complessa di default
else:
    password = generate_password(2000, TUTTI_ASCII)


print(password)