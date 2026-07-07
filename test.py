from embedding import text_to_embeddings



data = ["abc","def","ghi"]

chunks1 = text_to_embeddings(data)

print(len(chunks1[0]))






















# from chunking import split_text

# text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# chunks = split_text(text,chunk_size=5)

# print(chunks)