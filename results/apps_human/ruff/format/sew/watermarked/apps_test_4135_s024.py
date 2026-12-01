n = int(input())
t = input()
for i in range(1, n + 1):
    if 0 == n % i:
        t = t[0:i][::-1] + t[i:]
print(t)
