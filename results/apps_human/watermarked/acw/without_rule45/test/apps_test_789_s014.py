a = input()[::-1]
count = sum(2 * 2 ** i if a[i] == '7' else 2 ** i for i in range(len(a)))
print(count)
