n = int(input())
a = [""] * n
b = [""] * n
c = [""] * n

for i in range(n):
    s = input()
    k = s.find(" ")
    a[i] = s[:k]
    b[i] = s[k + 1 :]
k = 0
p = list(map(int, input().split()))
for j in p:
    i = j - 1
    if k == 0:
        c[k] = min(a[i], b[i])
    else:
        if c[k - 1] < a[i] and not (c[k - 1] < b[i] and a[i] > b[i]):
            c[k] = a[i]
        elif c[k - 1] < b[i]:
            c[k] = b[i]
        else:
            print("NO")
            break
    k += 1
else:
    print("YES")
