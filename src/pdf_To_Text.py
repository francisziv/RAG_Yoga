from pypdf import PdfReader

reader = PdfReader("Yoga Protocol Book.pdf")
full_text = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        full_text += text + "\n\n"

with open("yoga_text.md", "w", encoding="utf-8") as f:
    f.write(full_text)

print("Saved to yoga_text.md")