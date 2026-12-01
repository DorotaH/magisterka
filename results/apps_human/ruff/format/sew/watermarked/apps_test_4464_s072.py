a, b, c = map(int, input().split())
bool = False
for i in range(1, 101):
    if i * a % b == c:
        bool = True
if not bool:
    print("NO")
else:
    print("YES")
