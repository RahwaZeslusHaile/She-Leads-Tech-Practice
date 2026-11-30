def isOdd(value: int):
  return value % 2 != 0

def someRecursive(values: list[int], predicate:  int )-> bool :
  if len(values) == 0:
    return False
 
  output= predicate(values[0])
  return output or someRecursive(values[1:],predicate)
print(someRecursive([2, 4, 7],isOdd))
print(someRecursive([2, 4, 6],isOdd))
print(someRecursive([],isOdd))
print(someRecursive([6,8,10],isOdd))
print(someRecursive([11,3,7,5],isOdd))