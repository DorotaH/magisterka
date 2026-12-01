M = 998_244_353
w, h = list(map(int, input().split()))
print(pow(2, w + h, M))
