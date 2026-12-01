a, b, c = map(int, input().split())

container1 = a - b
container2 = c - container1

if not container2 > 0:
    print(0)
else:
    print(container2)
