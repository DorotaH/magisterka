n = int(input())
arr = list(map(int, input().split()))
c = n
path = [n]

while 1 != c:
    c = arr[c - 2]
    path.append(c)

path = path[::-1]
print(*path)
