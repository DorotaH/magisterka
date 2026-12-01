h, w = map(int, input().split())
l = 2 * [0] * h
for i in range(h):
    c = input()
    l[i * 2] = c
    l[i * 2 + 1] = c
    
for i in range(h):
    print(l[i * 2])
    print(l[i * 2 + 1])
