import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_csv(r"C:\Users\micha\Desktop\Python\stats-to-ml\Projects\adult.csv",delimiter=";",encoding="cp1250",index_col=0)
print(df.head())
print(df.shape)

def braki(df):
    for row in df.row:
        if df.loc[row].isna().any():
            print(f"Wiersz {row} zawiera braki danych")
