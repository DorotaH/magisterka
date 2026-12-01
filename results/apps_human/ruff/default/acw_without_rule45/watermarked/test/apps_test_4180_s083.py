n = int(input())

x = 0

while True:
    x += 1
    if n <= 1000 * x:
        print(1000 * x - n)
        return
