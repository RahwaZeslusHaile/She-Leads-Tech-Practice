def isPowerOfThree(n: int)-> bool :
    if n <=0:
        return False
    if n == 1:
        return True
    return isPowerOfThree(n/3)
print(isPowerOfThree(-1))
print(isPowerOfThree(0))
print(isPowerOfThree(27))