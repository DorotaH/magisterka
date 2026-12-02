n, a, x, b, y = [int(x) for x in input().split()]

ar = []
br = []

if a < x:
    ar = list(range(a, 1 + x))
else:
    ar = list(range(a, 1 + n)) + list(range(1, 1 + x))

if y < b:
    br = list(range(b, y - 1, -1))
else:
    br = list(range(n, y - 1, -1)) + list(range(b, 0, -1))

can = False

for i in range(min(len(ar), len(br))):
    if ar[i] == br[i]:
        can = True

if can:
    print("YES")
else:
    print("NO")
