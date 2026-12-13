from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Iniciar sesión")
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


lbltitle = Label(window, text="Inicie sesión", font=("Arial Bold", 15))
lbltitle.grid(column=1, row=0)

usuariotxt = Label(window,  text="Usuario")
usuariotxt.grid(column=0, row=1)

contraseñatxt = Label(window, text="Contraseña")
contraseñatxt.grid(column=0, row=2)

userentry = Entry(window, width=12)
userentry.grid(column=1, row=1, padx=5, pady=5)
passwordentry = Entry(window, width=12)
passwordentry.grid(column=1, row=2)
comprobacion = Label(window, text="")
comprobacion.grid(column=1, row=3)

def clicked():
    user = userentry.get()
    password = passwordentry.get()

    if user in estudiantes and estudiantes[user] == password: #usuario en usuario y usuarios en usuario de usuarios
        messagebox.showinfo("Acceso permitido","Bienvenido al sistema")
        window.configure(bg="#78ffa0")
        
    else:
        messagebox.showerror("Error","Usuario o contraseña incorrectos")
        window.configure(bg="#ff7961")

btn = Button(window, text="Click para iniciar sesión", command=clicked)
btn.grid(column=2, row=1)

def newuser():
    user = userentry.get()
    password = passwordentry.get()
    if user == "" or password == "":
        messagebox.showerror("No se ha creado el usuario","Usuario o contraseña vacios")
        return
    else:
        estudiantes[user] = password
        messagebox.showinfo("Usuario creado","Se ha creado el usuario correctamente")
    

btnnewuser = Button(window, text="Click para registrarte", command=newuser)
btnnewuser.grid(column=2, row=3)

def delete():
    user = userentry.get()

    if user in estudiantes:
        del estudiantes[user]

        messagebox.showinfo("Usuario eliminado","Se borro el usuario correctamente")
    else:
        messagebox.showerror("Error","El usuario que querías borrar no existe")

btndelete = Button(window, text="Click borrar el usuario", command=delete)
btndelete.grid(column=0, row=4)
window.mainloop()