def make_divisors(n):
    divisors=list()
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n // i)
    return  divisors


def main():
    N=int(input())
    d=make_divisors(N)
    d.reverse()
    ans=float('inf')
    for i in range(N):
        if len(d) == 1:
            a = d.pop()
            ans = min(ans, (a-1)*2)
            break
        if len(d) == 0:
            break
        a, b = d.pop()-1, d.pop()-1
        ans=min(ans, b+a)
    print(ans)


def __starting_point():
    main()

__starting_point()
