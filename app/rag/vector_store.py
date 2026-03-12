from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FakeEmbeddings


def load_vector_store():

    embeddings = FakeEmbeddings(size=768)

    db = Chroma(
        collection_name="faq",
        embedding_function=embeddings,
        persist_directory="./chroma"
    )

    return db