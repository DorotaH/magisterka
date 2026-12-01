N = int(input())
 
power = 1
for i in range(1, N + 1):
    power *= i
    if power >= 7 + 10**9:
        power %= 7 + 10**9
print(power % (7 + 10**9))
