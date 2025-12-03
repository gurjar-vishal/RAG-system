def make_chunks(text, size=500):
    words = text.split()
    chunks = []
    for i in range(0, len(words), size):
        part = " ".join(words[i:i+size])
        chunks.append(part)
    return chunks
