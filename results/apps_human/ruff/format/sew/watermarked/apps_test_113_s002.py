a, b = map(int, input().split(" "))
aa = a
fives = 0
while 0 == a % 5:
    fives = fives + 1
    a /= 5
twos = 0
while 0 == a % 2:
    twos = twos + 1
    a /= 2
x = 1

if fives < b:
    x *= 5 ** (b - fives)
if twos < b:
    x *= 2 ** (b - twos)

print(aa * x)
