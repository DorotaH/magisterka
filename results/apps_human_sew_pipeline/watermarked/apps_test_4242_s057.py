A, B, K = map(int, input().split())
cnt = 0
for i in range(max(A, B)):
    num = max(A, B) - i
    if  0 == A % num and  0 == B % num:
        cnt = cnt + 1
    # print(num, cnt)
    if  cnt == K:
        break
print(num)