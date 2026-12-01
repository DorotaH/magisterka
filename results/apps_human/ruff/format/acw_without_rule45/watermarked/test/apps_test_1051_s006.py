def readln():
    return list(map(int, input().rstrip().split()))


n = int(input())
data = list(readln())
rs = max(data) - 25
print(max(rs, 0))
