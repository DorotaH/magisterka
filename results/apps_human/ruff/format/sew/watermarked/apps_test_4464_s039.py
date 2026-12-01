a, b, c = map(int, input().split())
A = []
for i in range(1, 1 + b):
    mod = i * a % b
    if mod in A:
        break
    A.append(mod)

A.sort()
i = A[1] if len(A) >= 2 else 0

if 0 == i and 0 == c:
    print("YES")
    return
elif i == 0 and c != 0:
    print("NO")
    return

if not c % i == 0:
    print("NO")
else:
    print("YES")
