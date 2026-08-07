from src.math_operations import add, sub

def test_add():
    assert add(2,3) == 5
    assert add(3,5) == 8
    assert add(5,-9)== -4

def test_sub():
    assert sub(3,2) == 1
    assert sub(5,2) == 3
    
