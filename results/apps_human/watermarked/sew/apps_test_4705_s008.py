n = int(input())

if not n >= 15:
    print(n * 800)
else:
    x = n * 800
    y = ( n // 15 ) * 200
    print(x - y)