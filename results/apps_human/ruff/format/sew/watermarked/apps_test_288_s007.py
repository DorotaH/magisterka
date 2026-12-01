# You lost the game.

n = int(input())

T = dict()


T[1] = 2
T[2] = 3
T[3] = 5
T[4] = 8

t = 1
r = 0
while r < 4 and n >= t:
    r = r + 1
    t = T[r]

while n >= t:
    r = r + 1
    t += T[r - 2]
    T[r] = t

print(r - 1)
