li = [2, 1]
N = int(input())
li.extend(li[i] + li[i + 1] for i in range(N))
print((li[N]))
