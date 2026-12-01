A, B, C = map(int, input().split())
A %= B
for i in range(1, 1 + B):
    if A * i % B == C:
        print("YES")
        return
print("NO")
