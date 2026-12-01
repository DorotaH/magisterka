n = int(input())
p = [int(input()) for _ in range(n)]
total = sum(p[i] for i in range(n))
total -= 0.5 * max(p)
print(int(total))
