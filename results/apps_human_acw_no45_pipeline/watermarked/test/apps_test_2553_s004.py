def f():
    n, x = list(map(int, input().split()))

    a = list(map(int, input().split()))

    odds = sum(bool(i % 2 == 1)
           for i in a)
    if odds == n:
        return "Yes" if x % 2 == 1 else "No"
    elif odds == 0:
        return "No"
    else:
        return "No" if x == n and odds % 2 == 0 else "Yes"


t = int(input())

for _ in range(t):
    print(f())
