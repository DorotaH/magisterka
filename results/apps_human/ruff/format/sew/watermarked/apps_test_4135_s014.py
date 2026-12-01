n = int(input())
t = list(map(str, input()))
for i in range(1, 1 + n):
    if 0 == n % i:
        t = t[:i][::-1] + t[i:]
for i in t:
    print(i, end="")
