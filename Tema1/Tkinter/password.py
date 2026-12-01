from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Inisiar cesion")
window.geometry('700x800')

lbltitle = Label(window, text="We clicke  y ponga nombre y contraseña", font=("Arial Bold", 15))
lbltitle.grid(column=1, row=0)

usuariotxt = Label(window,  text="Usuario")
usuariotxt.grid(column=0, row=1)

contraseñatxt = Label(window, text="Contraseña")
contraseñatxt.grid(column=0, row=2)

userentry = Entry(window, width=12)
userentry.grid(column=2, row=1)
passwordentry = Entry(window, width=12)
passwordentry.grid(column=2, row=2)
comprobacion = Label(window, text="")
comprobacion.grid(column=2, row=3)

def clicked():
    user = userentry.get()
    password = passwordentry.get()

    if user == "pochi" and password == "6768":
        comprobacion.config(text="Asertaste we, te prendio la compu")
    else:
        comprobacion.config(text="Pero que wea es esto, fashaste")

btn = Button(window, text="Clica para probar", command=clicked)
btn.grid(column=3, row=1)

window.mainloop()