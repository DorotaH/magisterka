n = int(input())
l = [0] * (1 + n)
l[0] = 2
l[1] = 1

if n == 1:
    ans = l[1]
else:
    for i in range(2, 1 + n):
        l[i] = l[i - 1] + l[i - 2]
    ans = l[-1]
print(ans)
