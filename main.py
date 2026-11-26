import tkinter as tk
from bj_szinek import BJPaletta
from tkinter import Frame

root=tk.Tk()
root.title("Színpaletta-generátor")
root.geometry("550x300")

cim=tk.Label(root,text="Színpaletta-generátor", font=("Arial", 16))
cim.pack(pady=15)

szinek=["#E8B4B8", "#A2D2C7", "#B8C6DB", "#F6D6A8", "#C5B4E3"]

tipus=tk.StringVar(value="Világos")

valasztas=tk.Frame(root)
valasztas.pack()

tk.Radiobutton(valasztas, text="Világos", variable=tipus, value="Világos").pack(side="left", padx=10)
tk.Radiobutton(valasztas, text="Sötét", variable=tipus, value="Sötét").pack(side="left", padx=10)

keret = tk.Frame(root)
keret.pack(pady=20)

mezok=[]
kodok=[]

for szin in szinek:
    oszlop =tk.Frame(keret)
    oszlop.pack(side="left", padx=5)
    mezo = tk.Label(oszlop,bg=szin,width=10,height=5)
    mezo.pack()
    mezok.append(mezo)
    kod=tk.Label(oszlop,text=szin)
    kod.pack()
    kodok.append(kod)
    kod.bind("<Button-1>", lambda esemeny, k=kod: masolas(k.cget("text")))

def masolas(szinkod):
    root.clipboard_clear()
    root.clipboard_append(szinkod)
    root.update()
    print("Másolva:", szinkod)

app=BJPaletta()

def uj_szinek():
    for mezo, kod in zip (mezok, kodok):

        szinkod = app.uj_szin(tipus.get())

        mezo.config(bg=szinkod)
        kod.config(text=szinkod)

gomb = tk.Button(root,text="Új színek generálása", command=uj_szinek)
gomb.pack(pady=10)

root.mainloop()