from pypdf import pdfreader

def extract_text(file):
    reader = pdfreader(file)

    text = ""
    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

        return text
    
