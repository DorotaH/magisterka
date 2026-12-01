A, B, C = map(int, input().split())

check = False
for i in range(1, B + 1):
    if (i * A) % B == C:
        check = True

print("YES" if check else "NO")
