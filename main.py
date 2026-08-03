from pypdf import PdfReader
from gtts import gTTS
from tkinter import Tk,filedialog

root = Tk()
root.withdraw()
pdf_path=filedialog.askopenfilename()

reader=PdfReader("book.pdf")
page=reader.pages[0]

text=page.extract_text()
print(text)

tts = gTTS(text=text, lang="tr")

tts.save("pdf_path")

print("Ses dosyası oluşturuldu.")