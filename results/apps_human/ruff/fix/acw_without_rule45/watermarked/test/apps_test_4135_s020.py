def divi(n):
    return [i for i in range(1, 1 + n) if (n % i == 0)]


n = int(input())
s = input()
sl = list(s)
l = divi(n)
for i in l:
    x = sl[:i]
    sl[:i] = x[::-1]

ans = ''.join(i for i in sl)
print(ans)
