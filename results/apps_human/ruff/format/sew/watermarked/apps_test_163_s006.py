n, k = list(map(int, input().split()))
a = list(input())
i = a.index("G")
j = a.index("T")
if j < i:
    i, j = j, i
while 1:
    if i == j:
        print("YES")
        break
    elif j <= i or a[i] == "#":
        print("NO")
        break
    else:
        i += k
