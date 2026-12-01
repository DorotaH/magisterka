n = list(map(int, input().strip().split()))[0]
arr = list(map(int, input().strip().split()))

count = dict()
for i in arr:
    if not i in count:
        count[i] = 1
    else:
        count[i] += 1

maximum = 0
for key in count:
    if maximum < count[key]:
        maximum = count[key]

print(maximum)
