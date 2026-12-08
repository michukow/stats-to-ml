import pandas as pd
import requests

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
df=pd.DataFrame(data)
print(df.to_string(index=False))