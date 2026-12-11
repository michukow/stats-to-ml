#Ćwiczenia na Zarządzanie Strategiczne II - Excel nie potrafił narysować tego
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv(r"C:\Users\micha\Desktop\Python\stats-to-ml\Projects\miasta.csv",delimiter=";",encoding="cp1250",index_col=0)
udzial=df.loc["Udzial w rynku [%]"]
ocena=df.loc["Ocena aplikacji dla klientow w Google Play [1-5]"]
operatorzy=["Orange","Plus","Play","T-Mobile","Premium Mobile",]

fig=plt.figure(figsize=(10,6))
ax=fig.add_subplot(111)

plt.scatter(udzial,ocena)
plt.xlabel("Udział w rynku [%]")
plt.ylabel("Ocena aplikacji dla klientow w Google Play [1-5]")
plt.title("Zależność między udziałem a oceną aplikacji")
plt.grid(True)
plt.legend()
for z,s,m in zip(udzial,ocena,operatorzy):
    ax.annotate(m,(z,s),xytext=(5,5),textcoords="offset points",fontsize=9)
plt.show()
