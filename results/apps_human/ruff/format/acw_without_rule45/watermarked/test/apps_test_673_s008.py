n, k = list(map(int, input().split()))

t = n // k
s = t * k
while n >= s:
    s += k
print(s)
