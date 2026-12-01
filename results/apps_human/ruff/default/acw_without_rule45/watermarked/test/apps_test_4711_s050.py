a, b, c = list(map(int, input().split()))
bell = [a, b, c]
bell.sort()
answer = bell[1] + bell[0]
print(answer)
