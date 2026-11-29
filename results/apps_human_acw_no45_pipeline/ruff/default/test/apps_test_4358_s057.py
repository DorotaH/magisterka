N = int(input())
p = [int(input()) for _ in range(N)]

answer = sum(p)

print(int(answer - 0.5 * max(p)))
