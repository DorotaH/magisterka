A = [int(i) for i in input().split()]
if (A[1] + A[0] + A[2] >= 22):
    print("bust")
if (A[1] + A[0] + A[2] < 22):
    print("win")
