road = input()
t = input()
cur = 0
for i in range(len(t)):
    if t[i] == road[cur]:
        cur = cur + 1
print(cur + 1)
