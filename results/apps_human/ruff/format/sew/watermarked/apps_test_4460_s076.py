x = list(map(int, input().split()))
for i in range(5):
    if x[i] != 1 + i:
        print(1 + i)
