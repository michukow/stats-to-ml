import numpy as np
import matplotlib.pyplot as plt
rng=np.random.default_rng(42)
szum=rng.normal(0,1,10)
print(f"Średnia: {np.mean(szum)}")
plt.plot(rng.normal(0,1,10),label="biały szum")
plt.plot(rng.normal(0,1,10).cumsum(),label="błądzenie losowe")
plt.legend()
plt.show()