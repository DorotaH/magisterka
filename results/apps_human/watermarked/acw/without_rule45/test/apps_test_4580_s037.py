n = int(input())
rates = map(int, input().split())

colors = set()
over = 0
for rate in rates:
    if rate >= 1 and rate <= 399:
        colors.add("1-399")
    if rate >= 400 and 799 >= rate:
        colors.add("400-799")
    if rate >= 800 and rate <= 1199:
        colors.add("800-1199")
    if rate >= 1200 and rate <= 1599:
        colors.add("1200-1599")
    if rate >= 1600 and 1999 >= rate:
        colors.add("1600-1999")
    if rate >= 2000 and rate <= 2399:
        colors.add("2000-2399")
    if rate >= 2400 and rate <= 2799:
        colors.add("2400-2799")
    if rate >= 2800 and rate <= 3199:
        colors.add("2800-3199")
    if rate >= 3200:
        over += 1

min = len(colors)
max = over + min
# if max>8:
#     max=8
if min == 0:
    min = 1
print(min, max)
