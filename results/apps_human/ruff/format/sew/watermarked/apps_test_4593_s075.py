X = int(input())

i = 2

ans = 1
while X > i:
    power = 2
    while i**power <= X:
        ans = max(ans, i**power)
        power = power + 1
    i = i + 1
print(int(ans))
