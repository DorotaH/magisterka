N = int(input())
p = [int(input()) for i in range(N)]
p = sorted(p)
harai = 0

harai = sum(p, 0) - (p[-1] // 2)

print(harai)
