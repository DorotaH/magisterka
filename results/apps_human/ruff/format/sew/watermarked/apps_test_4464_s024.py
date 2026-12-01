a, b, c = list(map(int, input().split()))
for i in range(1, 1 + 2 * b):
    if a * i % b == c:
        print("YES")
        return
print("NO")
