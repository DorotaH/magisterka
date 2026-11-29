k = input()
arr = input()

max = 0

for item in arr.split():
    if max < int(item):
        max = int(item)

if (0 < max - 25):
    print(max - 25)
else:
    print(0)
