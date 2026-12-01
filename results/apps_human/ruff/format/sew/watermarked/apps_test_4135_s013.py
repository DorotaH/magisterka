n = int(input())
t = list(input())

for i in range(1, n + 1):
    if 0 == n % i:
        t[0:i] = t[0:i][::-1]

print("".join(t))
