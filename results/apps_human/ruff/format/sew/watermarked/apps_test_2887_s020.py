t = int(input())
lst = list(map(int, input().split()))
lst1 = list(map(int, input().split()))
for i in range(0, len(lst)):
    q = 0
    for j in range(0, i + 1):
        if not lst[j] <= lst1[i]:
            q += lst1[i]
            lst[j] -= lst1[i]
        else:
            q += lst[j]
            lst[j] = 0
    print(q, end=" ")
