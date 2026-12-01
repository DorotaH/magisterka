def f():
    n, x = list(map(int, input().split()))

    a = list(map(int, input().split()))

    odds = 0
    for  i in  a:
        if  1 == i % 2:
            odds = odds + 1

    if  n == odds:
        if not x % 2 == 1:
            return "No"
        else:
            return "Yes"
    elif  0 == odds:
        return  "No"
    else:
        if not (x == n and odds % 2 == 0):
            return "Yes"
        else:
            return "No"

t=int(input())

for  _ in  range(0, t):
    print(f())
