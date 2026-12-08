import pandas as pd
import requests
import matplotlib.pyplot as plt

url="https://api.open-meteo.com/v1/forecast"
params={
    "latitude": 50.06,
    "longitude": 19.94,
    "daily": ["sunrise","sunset"],
    "timezone": "Europe/Warsaw",
    "start_date": "2026-12-08",
    "end_date": "2026-12-15",
}

data=requests.get(url,params=params).json()["daily"]
wschody=data["sunrise"]
zachody=data["sunset"]
roznica=[(pd.to_datetime(zachody[i])-pd.to_datetime(wschody[i])).total_seconds()/3600 for i in range(len(wschody))]
df=pd.DataFrame(data)
df["roznica"]=roznica
print(df.to_string(index=False))

plt.plot(roznica,label="Długość trwania dni w grudniu")
plt.legend()
plt.show()