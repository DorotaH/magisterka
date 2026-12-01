a, b, c = map(int, input().split())
for i in range(b):
    if (i * a - c) % b == 0:
        print("YES")
        return
print("NO")
