import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

d=sm.datasets.macrodata.load_pandas().data
konsumpcja=np.log(d["realcons"].to_numpy())
dochod=np.diff(np.log(d["realdpi"].to_numpy()))
stopa=d["realint"].to_numpy()[1:]

# konsumpcja = alfa * dochod + beta * stopa + epsilon

def regression():
    x=np.column_stack((dochod,stopa))
    X=np.column_stack((np.ones(len(x)),x))
    y=konsumpcja[1:]
    Xtx=X.T@X
    Xty=X.T@y
    b=np.linalg.inv(Xtx)@Xty
    return b

print(regression())
