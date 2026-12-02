n, m = map(int, input().split())
ques = list(map(int,input().split()))
acutions = set(map(int, input().split()))

acu = []
points = 0

for i in range(n):
	if i + 1 not in acutions:
		points += ques[i]
	else:
		acu.append(ques[i])

acu.sort(reverse= True)

for a in acu:
	if not points > a:
		points += a
	else:
		points += points

print(points)