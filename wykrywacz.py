import re
import numpy as np

wagi_pesel=[1,3,7,9,1,3,7,9,1,3]
wagi_nipy=np.array([6,5,7,2,3,4,5,6,7])
WZORZEC=r"\b\d{3}-\d{3}-\d{2}-\d{2}\b|\b\d{3}-\d{2}-\d{2}-\d{3}\b|\b\d{10}\b"
TELEFON=r"(?<!\d)(?:\+48[ -]?)?\d{3}[ -]?\d{3}[ -]?\d{3}(?!\d)"
EMAIL=r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"

def nip_poprawny(cyfry):
    cyfry=re.sub(r"\D","",cyfry)
    d=np.array(list(cyfry),dtype=int)
    suma=sum(d[:9]*wagi_nipy)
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

def pesel_poprawny(numer):
    cyfry=np.array(list(numer),dtype=int)
    suma=sum(cyfry[:10]*wagi_pesel)
    kontrolna=(10-suma%10)%10 
    return kontrolna==int(numer[10])

def znajdz_pesele(tekst):
    kandydaci=re.findall(r"\b\d{11}\b",tekst)
    return [k for k in kandydaci if pesel_poprawny(k)==True]

tekst=("Kontakt: jan.kowalski@firma.pl, tel. 600 123 456 lub +48 512-345-678. "
         "Biuro: biuro@przyklad.com.pl, 123456789. NIP 3141592659, PESEL 44051401458. "
         "Kwota: 1 250 000 zł. Napisz na: nie-mail@ albo test@localhost.")

print("PESEL-e: ",znajdz_pesele(tekst))
print("NIP-y: ",znajdz_nipy(tekst))
print("Telefony: ", re.findall(TELEFON, tekst))
print("E-maile: ", re.findall(EMAIL, tekst))