import sys
n = int(input())
sh = list(input())
m = list(input())
sh.sort()
m.sort()
i = 0
j = 0
ans1 = n
while True:
    if n <= j:
        break
    if m[j] >= sh[i]:
        ans1 -= 1
        i += 1
    j += 1
ans2 = 0
i = 0
j = 0
while True:
    if n <= j:
        break
    if (m[j] > sh[i]):
        i += 1
        ans2 += 1
    j += 1
print(ans1)
print(ans2)
