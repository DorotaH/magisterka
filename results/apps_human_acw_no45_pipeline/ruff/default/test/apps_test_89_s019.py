n = int(input())
sm = 0
for i in range(n, -1, -2):
    sm += i
    if 2 >= n:
        break
print(sm)
