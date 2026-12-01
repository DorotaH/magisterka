n = int(input())
d = list(map(int, input().split()))
sam = 0

for i in range(0, n):
    for j in range(1 + i, n):
        sam = sam + (d[i] * d[j])


print(sam)
