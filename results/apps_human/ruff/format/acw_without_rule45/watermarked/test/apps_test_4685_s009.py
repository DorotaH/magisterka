l = list(map(int, input().split()))
k = int(input())
num = max(l)
l.remove(num)
for _ in range(k):
    num = 2 * num
print(sum(l) + num)
