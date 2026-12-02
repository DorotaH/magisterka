n = int(input())
a = list(map(int, input().split()))
s = set(a)
ma = 1
for i in s:
	k = a.count(i)
	ma = max(ma, k)
print(ma)
	
