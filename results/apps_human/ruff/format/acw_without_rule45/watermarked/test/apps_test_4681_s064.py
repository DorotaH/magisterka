N = int(input())
ANS = [2, 1]
ANS.extend(ANS[i] + ANS[i - 1] for i in range(1, N))
print(ANS[N])
