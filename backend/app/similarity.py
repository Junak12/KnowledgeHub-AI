import math


def cosine_similarity (a:list[float], b:list[float]) -> float :
    if len(a) != len(b) :
        raise ValueError("Vector must have same length")
    
    
    dot = sum(x * y for x, y in zip(a,b))
    length_a = math.sqrt(sum(x *x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    
    if length_a == 0 or length_b == 0 :
        return 0.0
    
    return dot / (length_a * length_b)