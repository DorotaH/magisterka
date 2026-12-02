n = int(input())
rates = map(int,input().split())

colors = set()
over = 0
for rate in rates:
    if  rate >= 1 and  rate <= 399:
        colors.add("1-399")
    if  rate >= 400 and  rate <= 799:
        colors.add("400-799")
    if  rate >= 800 and  rate <= 1_199:
        colors.add("800-1199")
    if  rate >= 1_200 and  rate <= 1_599:
        colors.add("1200-1599")
    if  rate >= 1_600 and  rate <= 1_999:
        colors.add("1600-1999")
    if  rate >= 2_000 and  rate <= 2_399:
        colors.add("2000-2399")
    if  rate >= 2_400 and  rate <= 2_799:
        colors.add("2400-2799")
    if  rate >= 2_800 and  rate <= 3_199:
        colors.add("2800-3199")
    if  rate >= 3_200:
        over=over+1

min = len(colors)
max = min + over
# if max>8:
#     max=8
if  min==0:
    min = 1
print(min,max)