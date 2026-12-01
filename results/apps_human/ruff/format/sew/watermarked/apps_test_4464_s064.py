a, b, c = list(map(int, input().split()))
for i in range(a, 1 + (a * b), a):
    if i % b == c:
        print("YES")
        return
print("NO")
