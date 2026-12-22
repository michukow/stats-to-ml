import numpy as np
import matplotlib.pyplot as plt

h=15
g=9.81
v0=100

t_lot=np.sqrt(2*h/g)
t=np.linspace(0,t_lot,100)
x=v0*t
y=h-0.5*g*t**2

fig,ax=plt.subplots()
ax.set_xlim(0,x.max()+10)
ax.set_ylim(0,h+10)
ax.set_aspect("equal")
ax.set_title("Rzut poziomu")
ax.set_xlabel("x")
ax.set_ylabel("y")

linia,=ax.plot([],[],lw=0.8)
punkt,=ax.plot([],[],"ro")
ax.legend()

for i in range(len(t)):
    linia.set_data(x[:i+1],y[:i+1])
    punkt.set_data([x[i]],[y[i]])
    plt.pause(0.01)

ax.plot(x[-1],y[-1],"go")
ax.legend()
plt.show()