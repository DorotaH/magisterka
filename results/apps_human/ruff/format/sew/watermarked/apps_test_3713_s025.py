def non_standard(s):
    result = 1
    for i in range(1, len(s)):
        result = result + (s[i] != s[i - 1])
    return min(2 + result, len(s))


m = int(input())
t = input()
print(non_standard(t))
