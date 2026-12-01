abc = sorted(list(map(int, input().split())), reverse=True)
print((sum(abc, 0) + (abc[0] * 9)))
