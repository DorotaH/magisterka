n = int(input())
al = list(map(int, input().split()))
bl = list(i + 1 for i in range(n))
cl = [a - b for a, b in zip(al, bl)]
cl.sort()
x = cl[n // 2]

ans = sum(abs(a - b - x) for a, b in zip(al, bl))
print(ans)
