from chunking import split_text

text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

chunks = split_text(text,chunk_size=5)

print(chunks)