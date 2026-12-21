import numpy as np
import matplotlib.pyplot as plt

n=10000
rng=np.random.default_rng(42)

x=np.concatenate([[0],rng.normal(0,1,n).cumsum()])
y=np.concatenate([[0],rng.normal(0,1,n).cumsum()])

fig,ax=plt.subplots()
ax.set_xlim(x.min()-10,x.max()+10)
ax.set_ylim(y.min()-10,y.max()+10)
ax.set_aspect("equal")
ax.set_title("Symulacja ruchu Browna")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.grid(True)
ax.plot(x[0],y[0],"ro",label="Start")

linia,=ax.plot([],[],lw=0.8,label="Ruch Browna")
ax.legend()

for i in range(0,n+1,10):
    linia.set_data(x[:i+1],y[:i+1])
    plt.pause(0.01)

ax.plot(x[-1],y[-1],"go",label="Koniec")
ax.legend()
plt.show()