a, b, c = map(int, input().split())
d = [(a * i) % b for i in range(1, b + 1)]
if not c in d:
    print("NO")
else:
    print("YES")
