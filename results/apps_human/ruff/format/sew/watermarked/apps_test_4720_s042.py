N = int(input())
sum = 0
for i in range(N):
    l, r = map(int, input().split())
    sum += 1 + (r - l)

print(sum)
