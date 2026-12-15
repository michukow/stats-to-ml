import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

H=12
n=10_000
rng=np.random.default_rng(42)

d=sm.datasets.macrodata.load_pandas().data
log_c=np.log(d["realcons"].to_numpy())
g=np.diff(log_c) 

X=np.column_stack([np.ones(len(g)-1),g[:-1]])
y=g[1:]
b=np.linalg.inv(X.T@X)@X.T@y
e=y-X@b
c,phi=b

poprzedni=g[-1]                        
sciezka=[]

for h in range(H):
    pomylka=rng.choice(e)
    nowy=c+phi*poprzedni+pomylka
    sciezka.append(nowy)
    poprzedni=nowy

print(np.round(sciezka,4))