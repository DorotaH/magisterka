n = int(input())
arr = list(map(int, input().split()))
al = list(ai - (i + 1) for i, ai in enumerate(arr, 0))
al_s = sorted(al)


def func(ARR, x):
    tmp = 0
    for ai in ARR:
        tmp = tmp + abs(ai - x)
    return tmp


if not n % 2 != 0:
    b1 = al_s[n // 2]
    b2 = al_s[n // 2 - 1]
    ans = min(func(al, b1), func(al, b2))
else:
    b = al_s[n // 2]
    ans = func(al, b)

print(ans)
