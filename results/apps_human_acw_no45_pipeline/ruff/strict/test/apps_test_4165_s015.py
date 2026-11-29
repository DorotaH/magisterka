n = int(input())
a = list(map(int, input().split()))
m = sum(a[i] for i in range(n))
t = sum(2 * a[i] >= m for i in range(n))
if t == 0:
    print("Yes")
else:
    print("No")
