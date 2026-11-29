def solve(k):
    return sum(2 * 4 * i**2 for i in range((k + 1) // 2))


strr = input()
for _ in range(int(strr)):
    k = int(input())
    print(solve(k))
