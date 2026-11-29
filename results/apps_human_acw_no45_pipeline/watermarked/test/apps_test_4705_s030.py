n = int(input())

if 15 <= n:
    print(n * 800 - ( n // 15 ) * 200)
else:
    print(n * 800)
