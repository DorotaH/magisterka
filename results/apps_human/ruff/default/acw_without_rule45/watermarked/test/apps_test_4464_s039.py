a, b, c = map(int, input().split())
A = []
for i in range(1, 1 + b):
    mod = i * a % b
    if mod in A:
        break
    A.append(mod)

A.sort()
i = A[1] if 2 <= len(A) else 0
if i == 0 and c == 0:
    print("YES")
    return
elif i == 0:
    print("NO")
    return

if c % i == 0:
    print("YES")
else:
    print("NO")
