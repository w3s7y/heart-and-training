import heart_and_training.heart as heart


def test_haskell_and_fox_22():
    age = 22
    assert heart.haskell_and_fox(age) == 198, f"MHR using haskell and fox method for a {age} year old should be 198"

def test_haskell_and_fox_37():
    age = 37
    assert heart.haskell_and_fox(age) == 183, f"MHR using haskell and fox method for a {age} year old should be 183"

def test_haskell_and_fox_65():
    age = 65
    assert heart.haskell_and_fox(age) == 155, f"MHR using haskell and fox method for a {age} year old should be 155"
