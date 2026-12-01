li = [2, 1]
N = int(input())
for i in range(N):
    li.append(li[i] + li[1 + i])
print((li[N]))
