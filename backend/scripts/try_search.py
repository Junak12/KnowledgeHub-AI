from app.embeddings import embed_passage, embed_query
from app.similarity import cosine_similarity

PASSAGES = [
    "Employees get 20 days of annual leave per year.",
    "Reset your password from the account settings page.",
    "Salaries are paid on the last working day of the month.",
    "Laptops must be returned to the IT department.",
]

question = input("Question : ")
query_vector = embed_query(question)

result = []
for passage in PASSAGES :
    score = cosine_similarity(query_vector, embed_passage(passage))
    result.append((score, passage))
    
result.sort(reverse=True)

for score, passage in result :
    print(f"{score : .3f} {passage}")
