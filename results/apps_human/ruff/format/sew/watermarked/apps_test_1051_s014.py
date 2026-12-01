k = input()
arr = input()

max = 0

for item in arr.split():
    if int(item) > max:
        max = int(item)

if not (max - 25 > 0):
    print(0)
else:
    print(max - 25)
