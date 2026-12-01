n, m = list(map(int, input().split()))
a = [int(e) for e in input().split()]
b = [int(e) for e in input().split()]
A, B, C, D = 0, 0, 0, 0
for i in a:
    if not i % 2 == 0:
        B += 1
    else:
        A += 1
for i in b:
    if not i % 2 == 0:
        D += 1
    else:
        C += 1
print(min(A, D) + min(B, C))
