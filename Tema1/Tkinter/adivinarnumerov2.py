from tkinter import *
from tkinter import messagebox
import random          #Establecer tamaño de la ventana

window = Tk()                       #Para crear una ventana
window.title("adivina el numero")         #Darle un título a la ventana
window.geometry('800x600')
window.config(bg="lightblue")

titulo = Label(window, text="Guess el number my hermano", font=("Arial Bold", 15))  #añadir texto con formato
titulo.grid(column=0, row=0)

titulo_txt = Label(window, text="Adivina el numero maniga", font=("Arial", 10))  #añadir texto con formato
titulo_txt.grid(column=0, row=1) 

numero_adivinado = Entry(window, width=12)
numero_adivinado.grid(column=1, row=1)

imagen = PhotoImage(file="fototarea.png")
imagen1 = imagen.subsample(1, 2)
lblimagen = Label(window, image = imagen1)
lblimagen.grid(column=3, row=3)


respuesta = Label(window, text="")  #añadir texto con formato
respuesta.grid(column=1, row=2) 
numero_maximo = Label(window, text="")
numero_maximo.grid(column=1, row=3)
intentos = 0
max_num = 100

def clicked():
    global max_num, intentos, numero_maximo   #usa una variable fuera de la funcion
    numero_random = random.randint(1,max_num)
    window.config(bg="lightblue")
    try:
        if int(numero_adivinado.get()) == numero_random:
            respuesta.configure(text=f"asertaste wey, te aventaste {intentos}")
            intentos = 0
            max_num = 100
            window.config(bg="green")
            
        else:
            respuesta.configure(text=f"fallaste brochacho, el number was {numero_random}")
            numero_maximo.configure(text=f"El numero maximo es {max_num}, carnal")
            intentos +=1
            max_num -=1
    except ValueError:
        messagebox.showerror("Fallito", "Te equivocaste parce")
        

btn = Button(window, text="pulsa aqui weyy", command=clicked)  #crea boton
btn.grid(column=2, row=1)

window.mainloop()
