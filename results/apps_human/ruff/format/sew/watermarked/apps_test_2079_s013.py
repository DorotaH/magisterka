from collections import defaultdict

n = int(input())
a = list(map(int, input().split()))
z = defaultdict(list)
temp1 = []
temp2 = []
for i in range(0, n):
    z[a[i]] = 1 + i
    temp1.append(a[i])
s = input()
temp1.sort(reverse=True)

for i in s:
    if not (i == "0"):
        print(z[temp2.pop()], end=" ")
    else:
        x = temp1.pop()
        print(z[x], end=" ")
        temp2.append(x)
