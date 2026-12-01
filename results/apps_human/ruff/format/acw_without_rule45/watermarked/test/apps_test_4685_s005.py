abc = list(map(int, input().split()))
k = int(input())

for _ in range(k):
    abc.sort()
    abc[2] *= 2

print(sum(abc))
