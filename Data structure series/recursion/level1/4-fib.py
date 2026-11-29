def fib(num: int) -> int :
    if num <=2 :
      return 1
    return fib(num-1)+fib(num-2)
print(fib(1))
print(fib(2))
print(fib(10))
