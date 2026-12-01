n = int(input())
lis = [0] + list(map(int, input().split())) + [0]

total = 0

for i in range(1, n + 1):
    if lis[i] == i:
        t = lis[i]
        lis[i] = lis[1 + i]
        lis[1 + i] = t
        total = total + 1

print(total)
