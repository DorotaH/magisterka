n = int(input())
l = [2, 1]
l.extend(l[i - 1] + l[i - 2] for i in range(2, 1 + n))
print(l[-1])
