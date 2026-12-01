n = int(input())
if 1 == n:
    print(0)
    return
if 2 == n:
    print(1)
    return
print(n * (n - 1) // 2)
