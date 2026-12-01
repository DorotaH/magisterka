a = input()[::-1]
count = 0
for i in range(len(a)):
    if not a[i] == '7':
        count += 2 ** i
    else:
        count += 2 ** i * 2
print(count)