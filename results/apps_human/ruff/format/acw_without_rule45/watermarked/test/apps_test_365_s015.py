n, x = list(map(int, input().split()))
a = list(map(int, input().split()))
s = sum(i for i in a)
if (s == x - n + 1) or (n == 0):
    print("YES")
else:
    print("NO")
