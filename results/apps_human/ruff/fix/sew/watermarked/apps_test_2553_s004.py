def f():
    n, x = list(map(int, input().split()))

    a = list(map(int, input().split()))

    odds = 0
    for  i in  a:
        if  i % 2 == 1:
            odds = odds + 1

    if  n == odds:
        if not x % 2 == 1:
            return "No"
        return "Yes"
    if  odds == 0:
        return  "No"
    if not (x == n and odds % 2 == 0):
        return "Yes"
    return "No"

t=int(input())

for  _ in  range(t):
    print(f())
