n = int(input())
x, y = map(int, input().split())
dx, dy = n - x + 1, n - y + 1
cnt1, cnt2 = (
    min(x, y) + x - min(x, y) + y - min(x, y),
    min(dx, dy) + dx - min(dx, dy) + dy - min(dx, dy),
)
if not cnt1 <= cnt2:
    print("Black")
else:
    print("White")
