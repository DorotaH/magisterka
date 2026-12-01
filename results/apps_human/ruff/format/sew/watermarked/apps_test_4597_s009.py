a = int(input())
b = 1
for i in range(1, a + 1):
    b = i * b
    if b > 1_000_000_007:
        b = b % 1000000007
if not b < 1000000000:
    print((b % 1000000007))
else:
    print(b)
