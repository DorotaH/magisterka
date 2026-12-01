a, b, c = map(int, input().split())
for i in range(1, 1 + b):
    k = (i * a) % b
    if c == k:
        print("YES")
        return
print("NO")
