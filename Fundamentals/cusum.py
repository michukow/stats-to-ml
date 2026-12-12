import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

d=sm.datasets.macrodata.load_pandas().data
y=np.diff(np.log(d["realcons"].to_numpy()))
dochod=np.diff(np.log(d["realdpi"].to_numpy()))
stopa=d["realint"].to_numpy()[1:]

X=sm.add_constant(np.column_stack([dochod,stopa]))
model=sm.RecursiveLS(y,X).fit()

model.plot_cusum()
plt.show()