n, x = list(map(int, input().split()))
distress = 0
for _ in range(n):
    c, amount = input().split()
    amount = int(amount)
    if not c == "-":
        x += amount
    else:
        if amount <= x:
            x -= amount
        else:
            distress += 1
print(str(x) + " " + str(distress))
