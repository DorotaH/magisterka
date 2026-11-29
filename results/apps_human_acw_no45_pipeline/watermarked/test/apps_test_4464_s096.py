A, B, C = map(int, input().split())

check = any((i * A) % B == C for i in range(1, B + 1))
print("YES" if check else "NO")
