n = int(input())
l = [2, 1]

l.extend(l[-1] + l[-2] for _ in range(85))
print(l[n])
