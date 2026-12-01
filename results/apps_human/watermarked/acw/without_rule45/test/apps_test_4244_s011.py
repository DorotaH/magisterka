N = int(input())
A = [int(x) for x in input().split()]
count = sum(pow(A[j] - round(sum(A) / len(A)), 2) for j in range(len(A)))
print(count)
