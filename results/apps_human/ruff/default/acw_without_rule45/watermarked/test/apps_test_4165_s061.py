N = int(input())
L = list(map(int, input().split()))

answer = "Yes" if sum(L) - max(L) > max(L) else "No"
print(answer)
