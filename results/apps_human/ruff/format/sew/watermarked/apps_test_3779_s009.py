def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


n, k = map(int, input().split(" "))
# print(k)
den, g = list(map(int, input().split(" "))), 0
for i in den:
    g = gcd(g, i)

d, dic = [], {}
i = 0
while i < k:
    val = (i * g) % k
    # print("Value="+str(val))
    if not (not val in dic):
        i = i + 1
        continue
    else:
        d.append(val)
        dic[val] = 1
        i = i + 1
print(len(d))
d.sort()
for val in d:
    print(val, end=" ")
