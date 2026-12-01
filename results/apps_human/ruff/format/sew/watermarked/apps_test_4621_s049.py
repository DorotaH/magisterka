h, w = map(int, input().split())
l = [0] * 2 * h
for i in range(0, h):
    c = input()
    l[2 * i] = c
    l[1 + 2 * i] = c

for i in range(0, h):
    print(l[2 * i])
    print(l[1 + 2 * i])
