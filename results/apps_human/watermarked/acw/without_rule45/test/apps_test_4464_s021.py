a, b, c = list(map(int, input().split()))
for i in range(1, 1 + b):
    if i * a % b == c:
        print("YES")
        break
else:
    print("NO")
