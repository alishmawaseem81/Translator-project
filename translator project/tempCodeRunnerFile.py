from tkinter import *
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES
from PIL import Image, ImageTk
root = Tk()
root.title("Google Translator 2.0")
root.geometry("1080x400")
root.resizable(False, False)
root.configure(background="white")

translator = Translator()

# language mapping
lang_names = list(LANGUAGES.values())
lang_codes = list(LANGUAGES.keys())

def label_change():
    label1.config(text=combo1.get())
    label2.config(text=combo2.get())
    root.after(1000, label_change)

def translate_now():
    try:
        text = text1.get(1.0, END)
        src_lang = lang_codes[lang_names.index(combo1.get())]
        dest_lang = lang_codes[lang_names.index(combo2.get())]

        translated = translator.translate(text, src=src_lang, dest=dest_lang)
        text2.delete(1.0, END)
        text2.insert(END, translated.text)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Icons
from PIL import Image, ImageTk

icon = Image.open("google.png")
icon = icon.resize((32, 32))   # optional
image_icon = ImageTk.PhotoImage(icon)
root.iconphoto(False, image_icon)


arrow_image = PhotoImage(file="arrow.png")
Label(root, image=arrow_image).place(x=460, y=50)

# Comboboxes
combo1 = ttk.Combobox(root, values=lang_names, font="Roboto 14", state="readonly")
combo1.place(x=110, y=20)
combo1.set("english")

combo2 = ttk.Combobox(root, values=lang_names, font="Roboto 14", state="readonly")
combo2.place(x=730, y=20)
combo2.set("Select language")

# Labels
label1 = Label(root, text="ENGLISH", font="segoe 30 bold", bg="white", width=18, bd=5, relief=GROOVE)
label1.place(x=10, y=50)

label2 = Label(root, text="URDU", font="segoe 30 bold", bg="white", width=18, bd=5, relief=GROOVE)
label2.place(x=620, y=50)

# Text box 1
f = Frame(root, bg="black", bd=5)
f.place(x=10, y=118, width=440, height=210)

text1 = Text(f, font="Roboto 20", wrap=WORD)
text1.pack(fill=BOTH, expand=True)

scrollbar1 = Scrollbar(text1)
scrollbar1.pack(side=RIGHT, fill=Y)
text1.config(yscrollcommand=scrollbar1.set)
scrollbar1.config(command=text1.yview)

# Text box 2
f1 = Frame(root, bg="black", bd=5)
f1.place(x=620, y=118, width=440, height=210)

text2 = Text(f1, font="Roboto 20", wrap=WORD)
text2.pack(fill=BOTH, expand=True)

scrollbar2 = Scrollbar(text2)
scrollbar2.pack(side=RIGHT, fill=Y)
text2.config(yscrollcommand=scrollbar2.set)
scrollbar2.config(command=text2.yview)

# Button
Button(
    root,
    text="Translate",
    font=("Roboto", 15),
    bg="black",
    fg="white",
    cursor="hand2",
    command=translate_now
).place(x=476, y=250)

label_change()
root.mainloop()
