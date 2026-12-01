n = int(input())
p = list(int(input()) for _ in range(0, n))
p.append(p.pop(p.index(max(p))) // 2)
print(sum(p, 0))
