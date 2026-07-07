from pdf_reader import extract_text
from chunking import split_text


data = extract_text("sample.pdf")

chunks = split_text(data,chunk_size=5)

print(len(chunks))