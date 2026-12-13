from tkinter import *
import random          #Establecer tamaño de la ventana

window = Tk()                       #Para crear una ventana
window.title("Adivina el numero")         #Darle un título a la ventana
window.geometry('800x600')

titulo = Label(window, text="Guess el number", font=("Arial Bold", 15))  #añadir texto con formato
titulo.grid(column=0, row=0)

titulo_txt = Label(window, text="Adivina el numero", font=("Arial", 10))  #añadir texto con formato
titulo_txt.grid(column=0, row=1) 

numero_adivinado = Entry(window, width=12)
numero_adivinado.grid(column=1, row=1)

respuesta = Label(window, text="")  #añadir texto con formato
respuesta.grid(column=1, row=2) 
intentos = 0

def clicked():
    numero_random = random.randint(1,100)
    global intentos   #usa una variable fuera de la funcion
    if int(numero_adivinado.get()) == numero_random:
        respuesta.configure(text=f"Acertaste, te costó {intentos}")
        intentos = 0
    else:
        respuesta.configure(text=f"fallaste, el number era {numero_random}")
        intentos +=1

btn = Button(window, text="pulsa aqui", command=clicked)  #crea boton
btn.grid(column=2, row=1)

window.mainloop()
