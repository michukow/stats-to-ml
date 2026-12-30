import numpy as np
import matplotlib.pyplot as plt

n=100
rng=np.random.default_rng(42)
x=rng.uniform(0,10,n)
y=3*x+rng.normal(0,4,n)

def mse(b):
    n=len(x)
    return np.sum((y-b*x)**2)/n

bs=np.linspace(0,6,200)
straty=[mse(b) for b in bs]
b_min=bs[np.argmin(straty)]

print("b_min:",b_min)
print("X")

plt.plot(bs,straty)
plt.xlabel('b')
plt.ylabel('MSE')
plt.title('Funkcja straty (MSE) dla regresji liniowej')
plt.show()

