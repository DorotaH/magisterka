# 入力例は合うがWAになる

A, B = input(), input()


if not (A[0] == B[2] and A[1] == B[1] and A[2] == B[0]):
    print("NO")
else:
    print("YES")

# YESとNOにしないといけないところをYes、Noになっていた
