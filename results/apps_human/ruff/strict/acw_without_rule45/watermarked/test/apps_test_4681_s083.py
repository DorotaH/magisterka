n = int(input())
li = [2, 1]
li.extend(li[i - 1] + li[i] for i in range(1, n))
print((li[-1]))
