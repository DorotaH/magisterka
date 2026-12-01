A, B, T = map(int, input().split())

time = A
biscuits = 0

while 0.5 + T >= time:
    biscuits += B
    time += A

print(biscuits)
