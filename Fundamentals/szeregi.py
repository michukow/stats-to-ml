import numpy as np
import matplotlib.pyplot as plt
rng=np.random.default_rng(42)
n=100
szum=rng.normal(0,1,n)
plt.plot(rng.normal(0,1,n),label="biały szum")
plt.plot(rng.normal(0,1,n).cumsum(),label="błądzenie losowe")
plt.legend()
plt.show()

def regresja_pozorna(a):
    istotne=0
    for i in range(1000):
        x=a()
        y=a()
        X=np.column_stack([np.ones(n),x])
        b=np.linalg.inv(X.T@X)@X.T@y
        e=y-X@b
        s2=(e**2).sum()/(n-2)
        se=np.sqrt(s2*np.linalg.inv(X.T@X)[1,1])
        if abs(b[1]/se)>1.97:
            istotne+=1
    return istotne/1000

print("Szum:      ", regresja_pozorna(lambda: rng.normal(0,1,n)))
print("Błądzenie: ", regresja_pozorna(lambda: rng.normal(0,1,n).cumsum()))