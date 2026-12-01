import sys

# inf = open('input.txt', 'r')
# reader = (line.rstrip() for line in inf)
reader = (line.rstrip() for  line in  sys.stdin)
input = reader.__next__

n = int(input())
a = list(map(int, input().split()))
digits = [[] for _ in range(32)]
for  i, val in  enumerate(a, 0):
    shift=0
    while val > 0:
        if val & 1:
            digits[shift].append(i)
        val >>= 1
        shift += 1

for  i in  reversed(list(range(0, 32))):
    if 1 == len(digits[i]):
        idx = digits[i][0]
        a[0], a[idx] = a[idx], a[0]
        break

print(*a)

# inf.close()
