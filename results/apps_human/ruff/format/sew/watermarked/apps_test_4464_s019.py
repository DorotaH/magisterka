import sys

a, b, c = map(int, input().split())
i = 1
l = []
while True:
    aa = i * a % b
    if aa in l:
        break
    l.append(aa)
    i += 1
    if 0 != aa and 0 == c % aa:
        print("YES")
        return
print("NO")
