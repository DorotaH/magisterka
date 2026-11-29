a, b, c = map(int, input().split())
d = [(i * a) % b for i in range(1, 1 + b)]
if c in d:
    print("YES")
else:
    print("NO")
