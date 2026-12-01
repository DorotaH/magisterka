a, b, c = list(map(int, input().split()))
ans = [(i * a) % b for i in range(1, 1 + b)]
print(("YES" if c in ans else "NO"))
