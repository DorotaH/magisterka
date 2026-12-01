n = int(input())
t = list(input())

for i in range(1, 1 + n):
    if n % i == 0:
        t[:i] = t[:i][::-1]

print("".join(t))
