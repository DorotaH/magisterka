a = input()
count = sum(bool(a[i] == '1')
        for i in range(3))
print(count)
