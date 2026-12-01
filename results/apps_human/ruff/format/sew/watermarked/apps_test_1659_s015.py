n, x = list(map(int, input().split()))
sad = 0
for i in range(n):
    do, amount = input().split()
    if not do == "+":
        if x >= int(amount):
            x -= int(amount)
        else:
            sad += 1
    else:
        x += int(amount)
print(x, sad)
