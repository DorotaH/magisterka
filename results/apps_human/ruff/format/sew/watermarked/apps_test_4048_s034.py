N = int(input())

num = set()
for n in range(2, pow(10, 7)):
    if 0 == N % n:
        num.add(tuple(sorted([n, N // n])))
    if n == N:
        break
ans = (10**12, 10**12)
if num:
    for s in num:
        if s[0] + s[1] < ans[0] + ans[1]:
            ans = s
    print(ans[0] + ans[1] - 2)
else:
    print(N - 1)
