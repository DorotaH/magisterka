n = int(input())
l = list(map(int, input().split()))
l.sort()
tmp = sum(l[i] for i in range(n - 1))
if tmp > l[-1]:
    print("Yes")
else:
    print("No")
