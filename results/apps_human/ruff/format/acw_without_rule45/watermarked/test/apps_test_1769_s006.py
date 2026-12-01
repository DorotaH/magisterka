a = int(input())
b = int(input())
arr1 = list(range(1 + b, a + b + 2))
arr2 = [1 + j for j in reversed(range(b))]
arr = arr1 + arr2
print(" ".join(map(str, arr)))
