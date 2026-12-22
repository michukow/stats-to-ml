import numpy as np
import matplotlib.pyplot as plt

g=9.81
dt=0.001
alfa=45

def lot(v0,alfa,k):
    alfa=np.radians(alfa)
    vx,vy=v0*np.cos(alfa),v0*np.sin(alfa)
    x,y=0.0,0.0
    xs,ys=[x],[y]
    while y>=0:
        v=np.sqrt(vx**2+vy**2)
        ax=-k*v*vx
        ay=-g-k*v*vy
        vx+=ax*dt
        vy+=ay*dt
        x+=vx*dt
        y+=vy*dt
        xs.append(x)
        ys.append(y)
    return np.array(xs),np.array(ys)

for k in [0,0.001,0.005]:
    xs,ys=lot(100,alfa,k)
    plt.plot(xs,ys,label=f"k = {k}, zasięg {xs[-1]:.0f} m")

plt.xlabel("x [m]")
plt.ylabel("y [m]")
plt.legend()
plt.show()