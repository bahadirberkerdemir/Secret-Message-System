from tkinter import *
from PIL import Image, ImageTk
from cryptography.fernet import Fernet as f

window = Tk()
window.title("Secret Messaging")
window.minsize(300,600)

image = Image.open('topsecret.png')
image = image.resize((150,150))
image = ImageTk.PhotoImage(image)
imgLabel = Label(window,image=image)
imgLabel.pack()

window.mainloop()