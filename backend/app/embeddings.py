from sentence_transformers import SentenceTransformer

MODEL_NAME = "intfloat/multilingual-e5-small"

model = SentenceTransformer(MODEL_NAME);

def embed_query(text:str) -> list[float] :
    return model.encode(f"query:{text}").tolist();

def embed_passage(text:str) ->list[float]:
    return model.encode(f"passage:{text}").tolist();