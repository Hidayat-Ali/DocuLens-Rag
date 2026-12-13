from langchain_huggingface import HuggingFaceEmbeddings

class EmbeddingService:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2",
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True}
            
            )
    def embed_documents(self,documents:list[str]) ->list[list[float]]:
        return self.embeddings.embed_documents(documents)
    def embed_query(self,query:str) ->list[float]:
        return self.embeddings.embed_query(query)
    