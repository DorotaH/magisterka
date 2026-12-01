a = int(input())
b = 1
for i in range(1, a + 1):
    b = i * b
    if b > 1000000007:
        b = b % 1000000007
if 1000000000 > b:
    print(b)
else:
    print((b % 1000000007))
