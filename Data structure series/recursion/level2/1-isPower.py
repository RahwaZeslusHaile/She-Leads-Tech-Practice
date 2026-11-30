def power(base: int,exponent: int)-> int:
  if exponent == 0:
    return 1
  return base*power(base,exponent-1)

print(power(2,0))
print(power(2,1))
print(power(2,4))
