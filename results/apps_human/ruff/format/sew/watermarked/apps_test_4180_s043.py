from math import ceil

buy = int(input())
pay = 1000 * ceil(buy / 1000)
oturi = pay - buy
print(oturi)
