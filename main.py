from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import base64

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


def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def save_and_encrypt_notes():
    title = titleEntry.get()
    message = messageText.get("1.0",END)
    master_secret = keyEntry.get()

    if len(title) == 0 or len(message) == 0 or len(master_secret) == 0:
            messagebox.showinfo(title="Error!", message="Please enter all information.")
    else:
        message_encrypted = encode(master_secret, message)

        try:
            with open("secret-text.txt", "a", encoding="UTF-8") as data_file:
                data_file.write(f'\n{title}\n{message_encrypted}')
        except FileNotFoundError:
            with open("secret-text.txt", "w", encoding="UTF-8") as data_file:
                data_file.write(f'\n{title}\n{message_encrypted}')
        finally:
            titleEntry.delete(0, END)
            keyEntry.delete(0, END)
            messageText.delete("1.0",END)

#decrypt notes

def decrypt_notes():
    message_encrypted = messageText.get("1.0", END)
    master_secret = keyEntry.get()

    if len(message_encrypted) == 0 or len(master_secret) == 0:
        messagebox.showinfo(title="Error!", message="Please enter all information.")
    else:
        try:
            decrypted_message = decode(master_secret,message_encrypted)
            messageText.delete("1.0", END)
            messageText.insert("1.0", decrypted_message)
        except:
            messagebox.showinfo(title="Error!", message="Please make sure of encrypted info.")


encButton = Button(text="Save & Encrypt", bg="black", font=("Arial",12, "bold"), fg="white", command=save_and_encrypt_notes)
encButton.grid(column=1,row=8,columnspan=3,pady=5)
decButton = Button(text="Decrypt", bg="black", font=("Arial",12, "bold"), fg="white",command=decrypt_notes)
decButton.grid(column=1,row=9,columnspan=3,pady=5)



window.mainloop()