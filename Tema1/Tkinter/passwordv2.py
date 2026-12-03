from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Inisiar cesion")
window.geometry('700x800')

estudiantes = {
    "marianini":"buzz",
    "pochi":"lucia",
    "notalepc":"polytrack",
    "crismas":"claude",
    "vox":"victoria",
    "psoe":"huida",
    "moi":"vr",
}


lbltitle = Label(window, text="We clicke abajo", font=("Arial Bold", 15))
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

    if user in estudiantes and estudiantes[user] == password: #usuario en usuario y usuarios en usuario de usuarios
        messagebox.showinfo("Tito Calderon","Acertaste broo")
    else:
        messagebox.showerror("Pero que dices loco","Usuario o contraseña incorrectos")

    # if user == "pochi" and password == "6768":
    #     comprobacion.config(text="Asertaste we, te prendio la compu")
    # else:
    #     comprobacion.config(text="Pero que wea es esto, fashaste")

btn = Button(window, text="Clica para probar", command=clicked)
btn.grid(column=3, row=1)

def newuser():
    user = userentry.get()
    password = passwordentry.get()
    estudiantes[user] = password
    if user == "" or password == "":
        messagebox.showerror("No se ha creado el usuario","Usuario o contraseña vacios")
    else:
        estudiantes[user] = password
        messagebox.showinfo("Tito Calderon","Usuario creado mi lidel")

btnnewuser = Button(window, text="Clica para registrarte maniga", command=newuser)
btnnewuser.grid(column=3, row=2)

def delete():
    user = userentry.get()

    if user in estudiantes:
        del estudiantes[user]

        messagebox.showinfo("Y que fue","Se borro el pendejo")
    else:
        messagebox.showerror("Pero que pollas chaval","Chee pero que desis, no esiste")

btndelete = Button(window, text="Clica borrar el usuario", command=delete)
btndelete.grid(column=4, row=3)
window.mainloop()