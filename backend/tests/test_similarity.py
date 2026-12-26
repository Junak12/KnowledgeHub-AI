import pytest

from app.similarity import cosine_similarity

LEAVE = [9, 1, 2]
VACATION = [8, 1, 3]
LAPTOP = [1, 9, 2]

def test_same_direction_scores_one() :
    assert cosine_similarity([1, 2], [2,4]) == pytest.approx(1.0)
    
def test_similar_meaning_scores_highe () :
    assert cosine_similarity(LEAVE, VACATION) > cosine_similarity(LEAVE, LAPTOP)
    
def test_different_lengths_raise_error():
    with pytest.raises(ValueError) :
        cosine_similarity([1, 2], [1, 2, 3])
    
