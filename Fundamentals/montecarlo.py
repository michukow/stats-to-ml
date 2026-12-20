import numpy as np
import statsmodels.api as sm

H=12
N=10000
rng=np.random.default_rng(42)

d=sm.datasets.macrodata.load_pandas().data
log_c=np.log(d["realcons"].to_numpy())
g=np.diff(log_c)

X=np.column_stack([np.ones(len(g)-1),g[:-1]])
y=g[1:]
b=np.linalg.inv(X.T@X)@ X.T@y
e=y-X@b
c,phi=b
sciezki=np.zeros((N,H))
poprzedni=np.full(N,g[-1])

for h in range(H):
    pomylka=rng.choice(e,size=N)
    nowy=c+phi*poprzedni+pomylka
    sciezki[:,h]=nowy
    poprzedni=nowy

print(sciezki.shape)
print("średni wzrost:", sciezki.mean())
print("teoria c/(1-phi):",c/(1-phi))