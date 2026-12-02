import csv
import re
import numpy as np

nipy=[]
pesele=[]
emaile_kontakt=[]
emaile_uwagi=[]
telefon_kontakt=[]
telefon_uwagi=[]

#WAGI
wagi_nipy=[6,5,7,2,3,4,5,6,7]
wagi_pesel=[1,3,7,9,1,3,7,9,1,3]

#WZORCE
WZORZEC=r"\b\d{3}-\d{3}-\d{2}-\d{2}\b|\b\d{3}-\d{2}-\d{2}-\d{3}\b|\b\d{10}\b"
TELEFON=r"(?<!\d)(?:\+48[ -]?)?\d{3}[ -]?\d{3}[ -]?\d{3}(?!\d)"
EMAIL=r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"


def pesel_poprawny(numer):
    cyfry=np.array(list(numer),dtype=int)
    suma=sum(cyfry[:10]*wagi_pesel)
    kontrolna=(10-suma%10)%10 
    return kontrolna==int(numer[10])

def znajdz_pesele(tekst):
    kandydaci=re.findall(r"\b\d{11}\b",tekst)
    for k in kandydaci:
        if pesel_poprawny(k)==True:
            pesele.append(k)

def nip_poprawny(cyfry):
    cyfry=re.sub(r"\D","",cyfry)
    d=np.array(list(cyfry),dtype=int)
    suma=sum(d[:9]*wagi_nipy)
    reszta=suma%11
    if reszta==10:
        return False
    return reszta==d[9]

def znajdz_nipy(tekst):
    for kandydat in re.findall(WZORZEC,tekst):
        cyfry=re.sub(r"\D","",kandydat)
        if nip_poprawny(cyfry)==True:
            nipy.append(cyfry)

def data_search(file_path):
    with open(file_path,mode="r",encoding="utf-8",newline="") as f:
        reader=csv.DictReader(f)
        for row in reader:
            znajdz_nipy(row["nip_klienta"])
            znajdz_pesele(row["uwagi"])
            emaile_kontakt.extend(re.findall(EMAIL,row["kontakt"]))
            emaile_uwagi.extend(re.findall(EMAIL,row["uwagi"]))
            telefon_kontakt.extend(re.findall(TELEFON,row["kontakt"]))
            telefon_uwagi.extend(re.findall(TELEFON,row["uwagi"]))
        return len(nipy),len(pesele),len(emaile_kontakt),len(emaile_uwagi),len(telefon_kontakt),len(telefon_uwagi)

nip,pesel,email_kontakt,email_uwagi,telefon_kontak,telefon_uwag=data_search("dane.csv")
print(f"NIP: {nip}")
print(f"PESEL: {pesel}")
print(f"EMAIL (e-maile): {email_kontakt}")
print(f"EMAIL (uwagi): {email_uwagi}")
print(f"TELEFON (kontakt): {telefon_kontak}")
print(f"TELEFON (uwagi): {telefon_uwag}")