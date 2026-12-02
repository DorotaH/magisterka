
ii = lambda : int(input())
mi = lambda : map(int, input().split())
li = lambda : list(map(int, input().split()))

k, x = mi()

if k * 500 >= x:
    print("Yes")
else:
    print("No")
