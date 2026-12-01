A, P = list(map(int, input().split(" ")))
if A == 0:
    print((0))
    return
A = A * 3
total = P + A

print((int(total // 2)))
