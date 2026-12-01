from fractions import gcd

i = int(input())
full = i // 2520
rest = i % 2520
ct = full * 576
for asdf in range(1, rest + 1):
    if 1 == gcd(asdf, 2520):
        ct = ct + 1
print(ct)
