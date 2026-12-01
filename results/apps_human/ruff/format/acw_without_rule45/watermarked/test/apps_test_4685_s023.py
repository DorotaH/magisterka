a, b, c = map(int, input().split())
k = int(input())

if max([a, b, c]) == c:
    ans = (2**k) * c + b + a
elif max([a, b, c]) == b:
    ans = (2**k) * b + a + c
else:
    ans = a * (2**k) + b + c
print(ans)
