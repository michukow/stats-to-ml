import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller

rng=np.random.default_rng(42)
d=sm.datasets.macrodata.load_pandas().data
konsumpcja=np.log(d["realcons"].to_numpy())
dochod=np.diff(np.log(d["realdpi"].to_numpy()))
stopa=d["realint"].to_numpy()[1:]

# konsumpcja = alfa * dochod + beta * stopa + epsilon

def adf(szereg,tol):
    wynik=adfuller(szereg)
    if wynik[1]<tol:
        return ("Szereg stacjonarny")
    else:
        return ("Szereg niestacjonarny")

print(f"Konsumpcja: {adf(konsumpcja,0.05)}")
print(f"Dochod: {adf(dochod,0.05)}")
print(f"Stopa: {adf(stopa,0.05)}")
print(f"Bialy szum: {adf(np.random.normal(0,1,100),0.05)}")
print(f"Błądzenie losowe: {adf(np.random.normal(0,1,100).cumsum(),0.05)}")

#Test
plt.plot(konsumpcja,label="konsumpcja")
plt.plot(dochod,label="dochod")
plt.plot(stopa,label="stopa")
plt.legend()
plt.show()