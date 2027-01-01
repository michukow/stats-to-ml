import numpy as np
import matplotlib.pyplot as plt

N=10000
n=1000000
E=np.ones(N)
rng=np.random.default_rng(42)

for _ in range (1,n):
    i,j=rng.choice(N,size=2,replace=False)
    razem=E[i]+E[j]
    u=rng.uniform(0,1)
    E[i]=u*razem
    E[j]=(1-u)*razem

print(f"Suma: {E.sum()}")
print(f"Średnia: {E.mean()}")
plt.hist(E,bins=50,density=True)
plt.plot(np.linspace(0,8,20),np.exp(-np.linspace(0,8,20)),color='red',label='Rozkład wykładniczy')
plt.yscale("log")
plt.show()