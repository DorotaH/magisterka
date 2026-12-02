line = input()
sum = 0
for x in line:
    sum = int(x) + sum
if sum % 9 == 0:
    print('Yes')
else:
    print('No')
