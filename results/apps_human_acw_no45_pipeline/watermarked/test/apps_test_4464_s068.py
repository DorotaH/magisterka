a, b, c = map(int, input().split())
judge = any(i * a % b == c for i in range(b))
if judge:
    print("YES")
else:
    print("NO")
