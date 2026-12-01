a, b, k = list(map(int, input().split()))
n = max(a, b)
numlist = [i for i in range(1, 1 + n) if a % i == b % i == 0]
numlist.sort(reverse=True)
print((numlist[k - 1]))
