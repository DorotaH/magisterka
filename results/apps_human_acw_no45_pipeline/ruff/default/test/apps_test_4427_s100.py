details = list(map(int, input().split()))
r = details[0]
D = details[1]
x = details[2]
current = x
for _ in range(10):
    thing = current * r - D
    print(thing)
    current = thing
