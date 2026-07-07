from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
import os 

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

def text_to_embeddings(chunks):

    embedding_model = GoogleGenerativeAIEmbeddings(
        model ="gemini-embedding-2-preview",
        google_api_key =api_key
    )
    embeddings = []
    for chunk in chunks:
        embedding = embedding_model.embed_documents(chunk)
        # embeddings.append(embedding)
    return embeddings