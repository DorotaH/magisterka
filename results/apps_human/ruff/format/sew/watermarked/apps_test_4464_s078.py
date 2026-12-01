a, b, c = map(int, input().split())
ans = False
for i in range(b):
    if i * a % b == c:
        ans = True

print("YES" if ans else "NO")
