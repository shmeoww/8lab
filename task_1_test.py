import pytest
from task_1 import factorial

@pytest.mark.parametrize("n,expected", [
    (0, 1),
    (1, 1),
    (2, 2),
    (3, 6),
    (4, 24),
    (5, 120),
    (10, 3628800),
])
def test_factorial_values(n, expected):
    assert factorial(n) == expected

@pytest.mark.parametrize("invalid_input", [
    -1,      
    -5,      
    3.14,    
    "5",     
    None,    
    True,    
])
def test_factorial_invalid_input(invalid_input):
    with pytest.raises((ValueError, TypeError)):
        factorial(invalid_input)