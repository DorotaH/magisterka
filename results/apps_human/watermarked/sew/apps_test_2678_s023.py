n = int(input())
lr = sorted(tuple(map(int, input().split())) for _ in range(n))

i = c = 0

while n > i:
    x=lr[i][1]

    while n > i and x >= lr[i][0]:
        if  lr[i][1] < x:
            x=lr[i][1]

        i = i + 1
        
    c = c + 1

print(c)