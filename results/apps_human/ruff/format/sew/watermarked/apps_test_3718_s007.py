import sys

n = int(input())
m = sorted(list(set(map(int, input().split()))))

f = False
for i in range(len(m) - 2):
    if m[1 + i] - m[i] <= 2 and m[2 + i] - m[1 + i] <= 2 and m[2 + i] - m[i] <= 2:
        print("YES")
        f = True
        break

if not f:
    print("NO")
