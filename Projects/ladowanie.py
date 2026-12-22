import numpy as np
import matplotlib.pyplot as plt

g=9.81
v0=890 #karabin Grot
alfa=45 # [stopni]

n=10000
rng=np.random.default_rng(42)

R=(v0**2*np.sin(2*alfa*np.pi/180))/g
zasiegi=[]

for i in range(n):
    v0_n=v0+rng.normal(0,1)
    alfa_n=alfa+rng.normal(0,1)
    R_1=(v0_n**2*np.sin(2*alfa_n*np.pi/180))/g
    zasiegi.append(R_1)

print(f"Mediana zasiegu: {np.percentile(zasiegi, 50):.2f} m")
print(f"20%: {np.percentile(zasiegi, 20):.2f} m")
print(f"80%: {np.percentile(zasiegi, 80):.2f} m")
plt.hist(zasiegi,bins=100)
plt.xlabel("zasięg [m]")
plt.ylabel("częstotliwość")
plt.show()