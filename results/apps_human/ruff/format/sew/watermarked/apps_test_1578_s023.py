n = int(input())

if 1 == n:
    print(0)
    return
if 2 == n:
    print(1)
    return

if n % 2 == 1:
    print(((n - 1) + 1) * ((n - 1) // 2))
else:
    print(((n - 1) + 1) * ((n - 1) // 2) + n // 2)
