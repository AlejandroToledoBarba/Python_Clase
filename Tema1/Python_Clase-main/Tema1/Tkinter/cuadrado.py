from tkinter import *

window = Tk()                       #Para crear una ventana
window.title("aplicasion")         #Darle un título a la ventana
window.geometry('600x500')          #Establecer tamaño de la ventana

lbl = Label(window, text="ookey lets gooo", font=("Arial Bold", 20))  #añadir texto con formato
lbl.grid(column=0, row=0)           #donde mostrar el texto
lbl2 = Label(window, text="")  #añadir texto con formato
lbl2.grid(column=0, row=1) 
txt = Entry(window, width=12)
txt.grid(column=1, row=0)

def clicked():
    res = int(txt.get())
    lbl2.configure(text=f"El cuadrado de {res} es {res * res}")

btn = Button(window, text="pulsa aqui weyy", command=clicked)  #crea boton
btn.grid(column=5, row=5)

window.mainloop()
