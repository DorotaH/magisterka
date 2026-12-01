a, b = int(input()), int(input())
arr1, arr2 = [i for i in range(b + 1, a + b + 2)], [j + 1 for j in reversed(range(b))]
arr = arr1 + arr2
print(" ".join(map(str, arr)))
