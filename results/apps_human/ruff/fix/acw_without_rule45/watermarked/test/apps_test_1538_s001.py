n = int(input())
d = list(map(int, input().split()))
s = dict.fromkeys(set(d), 0)
for i in d:
	s[i] += 1
print(max(s.values()))
