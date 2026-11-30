def isPalindrome(text: str)->bool :
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
      return False
    return isPalindrome(text[1:len(text)-1])

print(isPalindrome(""))
print(isPalindrome("hello"))
print(isPalindrome("racecar"))