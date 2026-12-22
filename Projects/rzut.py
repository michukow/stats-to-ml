import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(-10,10,100)
y=-x**(2)+x-10

fig,ax=plt.subplots()
ax.set_xlim(x.min()-10,x.max()+10)
ax.set_ylim(y.min()-10,y.max()+10)
ax.set_aspect("equal")
ax.set_title("Rzut poziomu")
ax.set_xlabel("x")
ax.set_ylabel("y")

linia,=ax.plot([],[],lw=0.8)
ax.legend()

for i in range(0,len(x)):
    linia.set_data(x[:i+1],y[:i+1])
    plt.pause(0.01)

ax.plot(x[-1],y[-1],"go")
ax.legend()
plt.show()