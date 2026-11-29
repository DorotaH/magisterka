N = int(input())

l = []
l = list(map(int, input().split()))

s = sum(l)
# find a place to hold the meeting
n = int((s / N * 2 + 1) // 2)

ans = sum((e - n) ** 2 for e in l)
print(ans)
