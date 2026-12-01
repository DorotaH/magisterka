a, b, c = list(map(int, input().split()))
ans = [(a * i) % b for i in range(1, b + 1)]
print(("YES" if c in ans else "NO"))
