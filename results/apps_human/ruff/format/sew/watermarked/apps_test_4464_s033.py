A, B, C = map(int, input().split())
for i in range(0, B):
    if (i + 1) * A % B == C:
        print("YES")
        return
print("NO")
