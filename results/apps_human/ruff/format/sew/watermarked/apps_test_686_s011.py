q = int(input())
out = []
for i in range(q):
    x, y = map(int, input().split())
    if not x - y == 1:
        out.append("YES")
    else:
        out.append("NO")
print("\n".join(out))
