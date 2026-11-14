from solutions.palindrome import is_palindrome

def test_palindrome():
    assert is_palindrome(121) == True
    assert is_palindrome(-121) == False
    assert is_palindrome(10) == False
    assert is_palindrome(12321) == True