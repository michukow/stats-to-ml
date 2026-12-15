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

print("stała c =", c)
print("phi     =", phi)
print("liczba reszt:", len(e))