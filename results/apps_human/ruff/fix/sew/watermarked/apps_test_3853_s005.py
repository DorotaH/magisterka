
r = 0

for _ in range(int(input())):

    k,a=[int(x) for x in input().split()]

    e=0;v=1

    while a>v: v=v*4;e=e+1

    r = max(r, e+k)

    r = max(r, 1+k)

print(r)