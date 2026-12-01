ingrd = [1, 1, 2, 7, 4]
qunty = list(map(int, input().split()))
mins = [v // ingrd[i] for i, v in enumerate(qunty)]
print(min(mins))


