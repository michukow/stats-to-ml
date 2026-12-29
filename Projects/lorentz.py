import numpy as np
import matplotlib.pyplot as plt

n=10000
rng=np.random.default_rng(42)

b=8/3
sigma=10
dt=0.01
rho=28

fig,ax=plt.subplots()
ax.set_xlim(-100,100)
ax.set_ylim(-100,100)
ax.set_aspect("equal")
ax.set_title("Układ Lorenza")

linia,=ax.plot([],[],lw=0.8,label="Trajektoria")
ax.legend()

x=np.zeros(n)
y=np.zeros(n)
z=np.zeros(n)
x[0]=1
y[0]=1
z[0]=1

for i in range(n-1):
    dx=sigma*(y[i]-x[i])
    dy=x[i]*(rho-z[i])-y[i]
    dz=x[i]*y[i]-b*z[i]
    x[i+1]=x[i]+dx*dt
    y[i+1]=y[i]+dy*dt
    z[i+1]=z[i]+dz*dt
    if i%10==0:
        linia.set_data(x[:i+1],y[:i+1])
        plt.pause(0.01)

ax.plot(x[-1],y[-1],"go",label="Koniec")
ax.legend()
plt.show()