N = int(input())
L = list(map(int, input().split()))
a = max(L)
L.remove(a)
s = sum(i for i in L)
if a < s:
    print("Yes")
else:
    print("No")
