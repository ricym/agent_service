from app.rag.vector_store import load_vector_store

db = load_vector_store()


def search_faq(query):

    docs = db.similarity_search(query, k=3)

    return "\n".join([d.page_content for d in docs])