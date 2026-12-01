k = int(input())
a = list(map(int, input().split()))
c = max(a)
if 25 >= c:
    print(0)
else:
    print(c - 25)
