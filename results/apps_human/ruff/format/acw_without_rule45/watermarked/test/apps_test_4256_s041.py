A, B, C = map(int, input().split())

answer = C if (C * A) <= B else B // A
print(answer)
