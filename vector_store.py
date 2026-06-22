import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="resumes")

def store_resume(resume_text):
    chunks = resume_text.split("\n")
    for i, chunk in enumerate(chunks):
        if chunk.strip():
            collection.add(documents=[chunk], ids=[str(i)])


def search_resume(query, n_results=5):
    results = collection.query(query_texts=[query], n_results=n_results)
    return results['documents'][0]