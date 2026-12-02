n, m = list(map(int, input().split()))
line = list(map(int, input().split()))
answer = 0
for _ in range(m):
    a, b = list(map(int, input().split()))
    s = sum(line[j] for j in range(a - 1, b))
    if s >= 0:
        answer += s
print(answer)    
