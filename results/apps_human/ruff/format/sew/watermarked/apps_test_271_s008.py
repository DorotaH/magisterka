n = int(input())
if not n % 10 <= 5:
    n += 10 - n % 10
else:
    n -= n % 10
print(n)
