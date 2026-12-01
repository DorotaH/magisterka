n, m = list(map(int, input().split(" ")))
prices = list(map(int, input().split(" ")))
money = list(map(int, input().split(" ")))

res = cur = 0
for price in prices:
    if money[cur] >= price:
        res = res + 1
        cur = cur + 1
    if cur >= len(money):
        break
print(res)
