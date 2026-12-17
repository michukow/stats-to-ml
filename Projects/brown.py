import numpy as np
import matplotlib.pyplot as plt

n=100
rng=np.random.default_rng(42)
x=[0]
y=[0]

for i in range(n):
    krok=rng.choice([-1,1])
    krok1=rng.choice([-1,1])
    x.append(x[i-1]+krok)
    y.append(y[i-1]+krok1)

plt.plot(x[0],y[0],'ro',label="Punkt początkowy")
plt.plot(x[n],y[n],'go',label="Punkt końcowy")
plt.plot(x,y,label="Ruch Browna")
plt.title("Symulacja ruchów Browna")
plt.xlabel("Kroki")
plt.ylabel("Pozycja")
plt.legend()
plt.grid(True)
plt.show()