N = int(input())

for i in range(11):
    if (i * 1000 >= N):
        print((i * 1000 - N))
        break
