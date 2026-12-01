input = __import__("sys").stdin.readline
MIS = lambda: map(int, input().split())

n, k = MIS()
prob = list(MIS())
while prob and k >= prob[0]:
    prob.pop(0)
while prob and k >= prob[-1]:
    prob.pop()
print(n - len(prob))
