input()
numbers = list(map(int, input().split(" ")))


def max2pow(number):
    answer = [y for y in range(0, 1000) if number % pow(2, y) == 0]
    return max(answer)


ans = [max2pow(x) for x in numbers]
ans = pow(2, max(ans))
ans1 = sum(bool(x % ans == 0)
       for x in numbers)
print(ans, ans1)
