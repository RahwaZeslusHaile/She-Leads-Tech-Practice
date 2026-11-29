def factorial(num: int)-> int:
  if num<=1:
    return 1
  return num *factorial(num-1)

print(factorial(0))#1
print(factorial(1))#1
print(factorial(3))#6
print(factorial(4))#24
