import re
import numpy as np

wagi=np.array([6,5,7,2,3,4,5,6,7])
WZORZEC=r"\b\d{3}-\d{3}-\d{2}-\d{2}\b|\b\d{3}-\d{2}-\d{2}-\d{3}\b|\b\d{10}\b"

def nip_poprawny(cyfry):
    cyfry=re.sub(r"\D","",cyfry)
    d=np.array(list(cyfry),dtype=int)
    suma=sum(d[:9]*wagi)
    reszta=suma%11
    if reszta==10:
        return False
    return reszta==d[9]

def znajdz_nipy(tekst):
    wynik=[]
    for kandydat in re.findall(WZORZEC,tekst):
        cyfry=re.sub(r"\D","",kandydat)
        if nip_poprawny(cyfry)==True:
            wynik.append(cyfry)
    return wynik

tekst = ("Faktura: NIP sprzedawcy 135-792-46-88, NIP nabywcy 3141592659, "
         "tel. 600-123-456, zamówienie 9990001110.")

print("Kandydaci:", re.findall(WZORZEC,tekst))
print("Prawdziwe NIP-y:",znajdz_nipy(tekst))