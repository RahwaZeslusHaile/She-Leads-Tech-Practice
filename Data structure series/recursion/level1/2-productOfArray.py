def productOfArray(numbers: list)-> int :
  if len(numbers)== 0:
    return 1
  return numbers[0] * productOfArray(numbers[1:])

print(productOfArray([]))
print(productOfArray([1,2]))
print(productOfArray([1,2,3,4]))
print(productOfArray([-2,0,3]))