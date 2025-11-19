def fib(n: int) -> int:

    # fibonacci -> 0 1 1 2 3 5 8 13 21 34 (=21+13) 55 (=34+21)
    # fib(2) = fib(1) + fib(0)

    if n <= 1:
        return n

    return fib(n-1) + fib(n-2)

# fib(2) = fib(1) + fib(0) = 1 + 0 = 1
# fib(3) = fib(2) + fib(1) = (fib(1) + fib(0)) + fib(1) = (1) + 1 = 2
# fib(4) = fib(3) + fib(2) = (fib(2) + fib(1)) + fib(2) 

ex1 = fib(0)
ex2 = fib(1)
ex3 = fib(3)
ex4 = fib(10)

print(f"ex1: {ex1}")
print(f"ex2: {ex2}")
print(f"ex3: {ex3}")
print(f"ex4: {ex4}")