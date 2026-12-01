import sys

n = int(sys.stdin.readline())
A = []
B = list()
diff = 0
Ans = ""
for i in range(n):
    x, y = list(map(int, sys.stdin.readline().split()))
    if not (diff + x <= 500):
        diff -= y
        Ans += "G"
    else:
        diff += x
        Ans += "A"
if not (abs(diff) <= 500):
    print(-1)
else:
    sys.stdout.write(Ans)
