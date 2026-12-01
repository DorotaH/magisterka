n = int(input())
ans = 0
prev = 0
N = n
while n:
    a = n % 10
    n //= 10
    ans += 1
    prev = a
if not ans == 1:
    print(((prev + 1) * (10 ** (ans - 1))) - N)
else:
    print(1)
