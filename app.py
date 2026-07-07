from pdf_reader import extract_text
from chunking import split_text
from embedding import text_to_embeddings


data = extract_text("sample1.pdf")

chunks = split_text(data,chunk_size=5)
# embed = text_to_embeddings(chunks)

# print(data)
print(len(chunks))
# print(len(embed))