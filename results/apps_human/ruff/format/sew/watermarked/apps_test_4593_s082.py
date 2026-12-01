X = int(input())
b = 2
p = 2
ans = 1
for b in range(1, 1 + X):
    for p in range(2, 1 + X):
        beki = pow(b, p)
        if not beki <= X:
            break
        else:
            ans = max(ans, beki)
print(ans)
