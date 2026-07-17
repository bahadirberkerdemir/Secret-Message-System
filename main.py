from tkinter import *
from PIL import Image, ImageTk
from cryptography.fernet import Fernet as f

window = Tk()
window.config(bg="dark red")
window.title("Secret Messaging")
window.minsize(330,600)

image = Image.open('topsecret.png')
image = image.resize((150,150))
image = ImageTk.PhotoImage(image)
imgLabel = Label(window,image=image)
imgLabel.grid(column=1,row=1,columnspan=3,pady=5)

titleLabel = Label(text="Enter your title: ", bg="dark red", font=("Arial",12, "bold"), fg="white")
titleLabel.grid(column=1,row=2,columnspan=3,pady=5)
titleEntry = Entry(width=35)
titleEntry.grid(column=1,row=3,columnspan=3,pady=5)

messageLabel = Label(text="Enter your secret message: ", bg="dark red", font=("Arial",12, "bold"), fg="white")
messageLabel.grid(column=1,row=4,columnspan=3,pady=5)
messageText = Text(width=35,height=15)
messageText.grid(column=1,row=5,columnspan=3,pady=5,padx=30)

keyLabel = Label(text="Enter master key: ", bg="dark red", font=("Arial",12, "bold"), fg="white")
keyLabel.grid(column=1,row=6,columnspan=3,pady=5)
keyEntry = Entry(width=35)
keyEntry.grid(column=1,row=7,columnspan=3,pady=5)

encButton = Button(text="Save & Encrypt", bg="black", font=("Arial",12, "bold"), fg="white")
encButton.grid(column=1,row=8,columnspan=3,pady=5)
decButton = Button(text="Decrypt", bg="black", font=("Arial",12, "bold"), fg="white")
decButton.grid(column=1,row=9,columnspan=3,pady=5)


window.mainloop()