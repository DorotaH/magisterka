a, b, c = list(map(int, input().split()))
data = [a]
if  b not in data:
    data.append(b)
if  c not in data:
    data.append(c)
print(len(data))