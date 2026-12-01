# A - Remaining Time

# 現在時刻はA時で、コンテストはB時間後に始まる
# コンテストの開始時刻は、24時間表記で何時か？


A, B = list(map(int, input().split()))

answer = B + A

if 24 > answer:
    print(answer)
else:
    print((answer - 24))
