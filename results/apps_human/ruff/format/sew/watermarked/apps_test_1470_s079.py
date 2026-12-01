x = int(input())
t = x // 11
if x % 11 == 0:
    print((t * 2))
elif x % 11 <= 6:
    print((1 + t * 2))
else:
    print((2 + t * 2))
