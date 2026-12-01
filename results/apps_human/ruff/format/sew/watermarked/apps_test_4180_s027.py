n = int(input())
r = n % 1_000
if not r == 0:
    otu = 1000 - r
    print(otu)
else:
    print("0")
