import pyttsx3, PyPDF2
from tkinter.filedialog import *

out_symbols = "/emdash.cyr"

book = askopenfile(mode="rb")
reader = PyPDF2.PdfReader(book)
pages = len(reader.pages)
print(pages)

for num in range(pages):
    page = reader.pages[num]
    text = page.extract_text()
    
    text_ex = text.split()
    for el in range(len(text_ex)):
        if text_ex[el] == "/emdash.cyr":
            text_ex[el] = ""
    text = " ".join(text_ex)

    player = pyttsx3.init()
    player.say(text)
    player.runAndWait()
    player.stop()