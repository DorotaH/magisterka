s = input()

arr = [
    abs(753 - int(str(s[i]) + str(s[i + 1]) + str(s[i + 2])))
    for i in range(0, len(s) - 2)
]
print(min(arr))
