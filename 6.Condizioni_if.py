#Scrivi un programma che:
# - Ha una variabile eta
# - Se eta < 18 stampa "sei minorenne"
# - Se eta è almeno 18 ma meno di 65 stampa "sei adulto"
# - Altrimenti stampa "sei anziano"

eta = int (input("Scrivi la tua eta:"))

if eta <18 : 
    print ("sei minorenne")
elif eta >= 18 and eta <65:
    print ("sei adulto")
else : 
    print ("sei anziano")
