import csv
import re
from typing import Any
import numpy as np

nipy=[]
pesele=[]
emaile_kontakt=[]
emaile_uwagi=[]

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
            row=row["nip_klienta"].strip()
            znajdz_nipy(row)
        for row in reader:
            row=row["uwagi"].strip()
            uwagi=(row.get("uwagi") or "").strip()
            znajdz_pesele(row)
        for row in reader:
            row=row["kontakt"].strip()
            emaile_kontakt.extend(re.findall(EMAIL,row))
        for row in reader:
            row=row["uwagi"].strip()
            uwagi=(row.get("uwagi") or "").strip()
            emaile_uwagi.extend(re.findall(EMAIL,row))
        return len(nipy),len(pesele),len(emaile_kontakt),len(emaile_uwagi)

print(f"NIP: {data_search('dane.csv')[0]}")
print(f"PESEL: {data_search('dane.csv')[1]}")
print(f"EMAIL (e-maile): {data_search('dane.csv')[2]}")
print(f"EMAIL (uwagi): {data_search('dane.csv')[3]}")