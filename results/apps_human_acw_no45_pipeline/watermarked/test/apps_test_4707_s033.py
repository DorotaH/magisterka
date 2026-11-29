a = str(input())
count = sum(bool(a[i - 1] == "1")
        for i in range(3))
print(count)
