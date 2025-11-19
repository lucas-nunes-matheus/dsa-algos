def fact(n: int, total=1) -> int:
    
    if n < 0:
        return -1

    if n <= 1:
        return 1

    if n == 2:
        return total * 2

    return fact(n-1, total*n)

c1 = fact(0)
c2 = fact(1)
c3 = fact(4)
c4 = fact(10)
c5 = fact(-10)

print(f"c1: {c1}")
print(f"c2: {c2}")
print(f"c3: {c3}")
print(f"c4: {c4}")
print(f"c5: {c5}")