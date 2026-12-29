import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt

H=12
N_SIM=10_000
rng=np.random.default_rng(42)

d=sm.datasets.macrodata.load_pandas().data
log_c=np.log(d["realcons"].to_numpy())
g=np.diff(log_c)

X=np.column_stack([np.ones(len(g)-1),g[:-1]])
y=g[1:]
b=np.linalg.inv(X.T@X)@X.T@y
e=y-X@b
c,phi=b

sciezki=np.zeros((N_SIM,H))
poprzedni=np.full(N_SIM,g[-1])
for h in range(H):
    nowy=c+phi*poprzedni+rng.choice(e,size=N_SIM)
    sciezki[:,h]=nowy
    poprzedni=nowy

poziom=log_c[-1]+sciezki.cumsum(axis=1)
p10,p50,p90=np.percentile(poziom,[10,50,90],axis=0)

wzrost=(np.exp(poziom[:,-1]-log_c[-1])-1)*100
print("wzrostza3lata,P10/P50/P90[%]:",np.percentile(wzrost,[10,50,90]).round(1))

OST=40
t_hist=np.arange(OST)
t_prog=np.arange(OST,OST+H)

plt.plot(t_hist,log_c[-OST:],color="black",label="dane")
plt.fill_between(t_prog,p10,p90,alpha=0.3,label="P10–P90")
plt.plot(t_prog,p50,label="mediana")
plt.xlabel("kwartał")
plt.ylabel("logkonsumpcji")
plt.legend()
plt.show()

print("log_c[-1]:", log_c[-1])
print("c, phi:", c, phi)
print("średni wzrost:", sciezki.mean())
print("p50:", p50.round(3))