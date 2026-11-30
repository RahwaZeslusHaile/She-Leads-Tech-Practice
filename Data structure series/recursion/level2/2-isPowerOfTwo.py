def isPowerOfTwo(n: int)->bool :
  if n == 1:
      return True
  
  if n == 0 or n % 2 != 0 :
    return False
  
  return isPowerOfTwo(n/2)

print(isPowerOfTwo(0))
print(isPowerOfTwo(3))
print(isPowerOfTwo(1))
print(isPowerOfTwo(16))