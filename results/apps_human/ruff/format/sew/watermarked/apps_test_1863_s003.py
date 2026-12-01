import sys

n = int(sys.stdin.readline())
ans = ""
diff = 0
for i in range(n):
    x, y = map(int, sys.stdin.readline().split())
    if not (diff + x <= 500):
        ans += "G"
        diff -= y
    else:
        ans += "A"
        diff += x
if not (abs(diff) <= 500):
    print("-1")
else:
    sys.stdout.write(ans)
