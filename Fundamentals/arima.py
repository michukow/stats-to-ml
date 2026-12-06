from statsmodels.tsa.arima.model import ARIMA
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

rng=np.random.default_rng(42)
d=sm.datasets.macrodata.load_pandas().data
y=np.log(d["realcons"].to_numpy())

#ARIMA - autoregresja, integracja, średnia ruchoma
H=12
ucz,test=y[:-H],y[-H:]
model=ARIMA(ucz,order=(1,1,0)).fit()
#print(model.summary())

prog=model.get_forecast(steps=H)
przedzial=prog.conf_int(alpha=0.05) 

t=np.arange(len(y))
plt.plot(t[:-H],ucz,label="dane uczące")
plt.plot(t[-H:],test,label="co naprawdę się stało")
plt.plot(t[-H:],prog.predicted_mean,label="prognoza")
plt.fill_between(t[-H:],przedzial[:,0],przedzial[:,1],alpha=0.3,label="95% przedział")
plt.legend()
plt.show()