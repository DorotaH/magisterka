n = int(input())
p = list(map(int, input().split()))

cnt = 0
increased = False

for i in range(n):
    if increased:
        increased = False

    elif p[i] == 1 + i:
        cnt += 1
        increased = True

print(cnt)
