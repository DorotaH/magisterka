n = int(input())
if n % 10 <= 5 :
    print(n - n % 10)
else:
    print(10 + n - n % 10)
