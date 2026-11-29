j = int(input())
s = [7, 4]
s1 = s
for i in range(11):
    ns = [4 + i * 10 for  i in  s1] + [7 + i * 10 for  i in  s1]
    s += ns
    s1 = ns

print(sorted(s).index(j) + 1)