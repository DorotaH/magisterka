from collections import defaultdict

X = list(map(int, input().split()))
Answers = [input() for _ in range(X[0])]
points = list(map(int, input().split()))
Sum = 0
for i in range(X[1]):
    Temp = defaultdict(int)
    for j in range(X[0]):
        Temp[Answers[j][i]] += 1
    Sum += max(Temp.values()) * points[i]
print(Sum)

# UB_CodeForces
# Advice: Gain your experience with participating in CodeForces contests
# Location: Behind my desk
# Caption: Contest time
# CodeNumber: 556
