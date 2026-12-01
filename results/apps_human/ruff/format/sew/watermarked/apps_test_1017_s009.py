parse_int = lambda: list(map(int, input().split()))

n = int(input())

res = 2 * (n // 3)
if n % 3 > 0:
    res = res + 1
print(res)
