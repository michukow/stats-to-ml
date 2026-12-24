import requests
import pandas as pd
import matplotlib.pyplot as plt

URL = "https://opensky-network.org/api/states/all"
OBSZAR = {"lamin": 49.5, "lamax": 50.6, "lomin": 19.0, "lomax": 20.8}

KOLUMNY = ["icao24", "znak", "kraj", "czas_poz", "ostatni_kontakt",
           "dlugosc", "szerokosc", "wys_baro", "na_ziemi", "predkosc",
           "kurs", "pionowa", "sensory", "wys_geo", "squawk", "spi", "zrodlo"]

r = requests.get(URL, params=OBSZAR, timeout=30)
r.raise_for_status()
dane = r.json()["states"] or []

df = pd.DataFrame([s[:17] for s in dane], columns=KOLUMNY)
df["znak"] = df["znak"].str.strip()
print(f"Samolotów w obszarze: {len(df)}")
print(df[["znak", "kraj", "wys_baro", "predkosc", "kurs"]])

w_locie = df[~df["na_ziemi"]]
plt.scatter(w_locie["dlugosc"], w_locie["szerokosc"], c=w_locie["wys_baro"], cmap="viridis")
plt.colorbar(label="wysokość [m]")
plt.plot(19.94, 50.06, "r*", markersize=15, label="Kraków")
plt.plot(19.78, 50.08, "k^", label="Balice")
for _, s in w_locie.iterrows():
    plt.annotate(s["znak"], (s["dlugosc"], s["szerokosc"]), fontsize=7)
plt.xlabel("długość geogr.")
plt.ylabel("szerokość geogr.")
plt.legend()
plt.show()