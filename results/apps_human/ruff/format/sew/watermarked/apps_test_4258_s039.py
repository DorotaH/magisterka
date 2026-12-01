a, b, t = list(map(int, input().split()))

time = 1
biscuit = 0

while time < 0.5 + t:
    if time % a == 0:
        biscuit += b
    time += 1

print(biscuit)
