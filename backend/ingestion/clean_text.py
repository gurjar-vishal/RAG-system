def clean(text):
    text = text.replace("\n", " ")
    text = " ".join(text.split())
    return text


