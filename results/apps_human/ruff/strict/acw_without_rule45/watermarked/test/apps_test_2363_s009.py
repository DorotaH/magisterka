def operate(a, b):
    if a > b:
        return (a - b) // b if (a - b) % b else (a - b) // b + 1
    if a < b:
        return (b - a) // a if (b - a) % a else (b - a) // a + 1


for _ in range(int(input())):
    a, b = [int(x) for x in input().split()]
    count = 0
    while a != 0 and b != 0:
        if a > b:
            factor = (a - b) // b + 1
            a -= factor * b
        else:
            factor = (b - a) // a + 1
            b -= a * factor
        count += factor
    print(count)
