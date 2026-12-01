A, P = list(map(int, input().split(" ")))
if 0 == A:
    print((0))
    return
A = A * 3
total = A + P

print((int(total // 2)))
