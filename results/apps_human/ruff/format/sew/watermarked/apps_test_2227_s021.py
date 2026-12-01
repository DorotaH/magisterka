s = input()
l = len(s)
k = [0 for i in range(0, l)]

start = 0
while True:
    temp = s.find("heavy", start, l)
    if temp == -1:
        break
    else:
        k[temp] = 1
        start = temp + 1

start = 0
while True:
    temp = s.find("metal", start, l)
    if temp == -1:
        break
    else:
        k[temp] = 2
        start = temp + 1

sol = ones = 0
for i in range(0, l):
    if 1 == k[i]:
        ones += 1
    elif 2 == k[i]:
        sol += ones

print(sol)
