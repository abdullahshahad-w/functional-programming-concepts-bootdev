# ?
from functools import lru_cache

# ?
@lru_cache()
def is_palindrome(word):
    if len(word) == 1 or len(word) == 0:
        return True

    return word[0] == word[len(word) - 1] and is_palindrome(word[1:-1])
