#Ćwiczenia na Zarządzanie Strategiczne II - Excel nie potrafił narysować tego
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv(r"C:\Users\micha\Desktop\Python\stats-to-ml\Projects\miasta.csv",delimiter=";",encoding="cp1250",index_col=0)
zarobki=df.loc["Średnie zarobki brutto"]
studenci=df.loc["Liczba studentów"]
miasta=["Białystok","Toruń","Kielce","Opole","Zielona Góra","Rzeszów"]

fig=plt.figure(figsize=(10,6))
ax=fig.add_subplot(111)

plt.scatter(zarobki,studenci)
plt.xlabel("Średnie zarobki brutto")
plt.ylabel("Liczba studentów")
plt.title("Zależność między zarobkami a liczbą studentów")
plt.grid(True)
plt.legend()
for z,s,m in zip(zarobki,studenci,miasta):
    ax.annotate(m,(z,s),xytext=(5,5),textcoords="offset points",fontsize=9)
plt.show()
