import math

n = input()
arr = [int(i) for i in n]
n = (
    10000 * int(arr[0])
    + 1000 * int(arr[2])
    + 100 * int(arr[4])
    + int(arr[3]) * 10
    + int(arr[1])
)
n = (n**5) % 100000
print("%05d" % n)
