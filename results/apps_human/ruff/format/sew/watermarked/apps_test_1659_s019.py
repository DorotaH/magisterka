# n = int(input())
n, x = list(map(int, input().split()))

sad = 0
for _ in range(n):
    sign, number = input().split()
    number = int(number)
    if not sign == "+":
        if number <= x:
            x -= number
        else:
            sad += 1
    else:
        x += number

print(x, sad)
