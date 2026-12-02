n = int(input())
x = int(input())

n %= 6

odd = n % 2

for _ in range(n):
    if (odd and x == 0) or (not odd and x != 1 and x == 2):
        x = 1
    elif odd and x == 1:
        x = 0
    elif odd or x != 1:
        pass
    else:
        x = 2
    odd = not odd

print(x)
