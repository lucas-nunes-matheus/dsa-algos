def fib(n: int) -> int:

    def aux(n, cur=0, prev=1):
        if n < 0:
            return cur

        return aux(n-1, cur+prev, prev)

    if n <= 1:
        return n

    return fib(n-1) + fib(n-2)

ex1 = fib(0)
ex2 = fib(1)
ex3 = fib(3)
ex4 = fib(50)

print(f"ex1: {ex1}")
print(f"ex2: {ex2}")
print(f"ex3: {ex3}")
print(f"ex4: {ex4}")