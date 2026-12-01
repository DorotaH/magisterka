a, b, c = map(int, input().split())
judge = False
for i in range(b):
    if i * a % b == c:
        judge = True
        break

if not judge:
    print("NO")
else:
    print("YES")
