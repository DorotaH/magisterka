def main():
    N = int(input())
    a = list(map(int, input().split()))
    a.sort()
    return sum(a[i] - a[i - 1] for i in range(1, N, 1))


print((main()))
