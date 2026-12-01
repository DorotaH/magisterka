from sys import stdin, stdout

prime = list()
factor = list()
count = list()
dist = list()
N = 0


def find_prime():
    nonlocal prime
    for i in range(2, 5_010):
        is_prime = True
        for j in prime:
            if 0 == i % j:
                is_prime = False
                break
        if is_prime is True:
            prime.append(i)


def calculate_factor(max):
    nonlocal prime
    nonlocal factor
    nonlocal dist
    factor = []
    for y in range(5010):
        factor.append([0 for x in range(len(prime))])
    dist, d = [0] * (max + 1), 0
    for i in range(1, 1 + max):
        temp = i
        factor[i] = list(factor[i - 1])
        for j, x in enumerate(prime):
            while 0 == temp % x:
                factor[i][j] += 1
                temp = temp / x
                d = d + 1
            if 1 == temp:
                dist[i] = d
                break


def dynamic_count():
    nonlocal count
    for i in range(1, len(count)):
        count[i] += count[i - 1]


def moving(i, left, right, d, current_factor):
    nonlocal count
    nonlocal prime
    nonlocal factor
    nonlocal N
    while factor[right][i] == factor[left][i]:
        d += ((2 * (count[right] - count[left - 1])) - N) * (
            factor[right][i] - current_factor[i]
        )
        current_factor[i] = factor[right][i]
        i = i - 1
        if i < 0:
            return d
    d += (2 * (count[right] - count[left - 1]) - N) * (
        factor[left][i] - current_factor[i]
    )
    current_factor[i] = factor[left][i]

    temp_left = right
    while left <= temp_left:
        if (
            factor[temp_left - 1][i] != factor[right][i] or temp_left == left
        ) and count[right] - count[temp_left - 1] > int(N / 2):
            if left < temp_left:
                d += (2 * (count[temp_left - 1] - count[left - 1])) * (
                    factor[left][i] - current_factor[i]
                )
            return moving(i, temp_left, right, d, current_factor)
        elif factor[right][i] != factor[temp_left - 1][i]:
            i -= 1
            right = temp_left - 1
            if i < 0:
                return d
        temp_left = temp_left - 1
    return d


def unanem():
    nonlocal prime
    nonlocal count
    nonlocal N

    if count[1] > int(N / 2):
        return 0
    current_factor = 5010 * [0]
    if count[5000] - count[4998] > int(N / 2):
        return moving(len(prime) - 3, 4_999, 5_000, 0, current_factor)
    for i, x in enumerate(prime, 0):
        counter = 0
        if i == 0:
            counter = count[1]
        else:
            counter = count[prime[i] - 1] - count[prime[i - 1] - 1]
        if counter > int(N / 2):
            return moving(i, prime[i - 1], prime[i] - 1, 0, current_factor)
    return 0


def main():
    nonlocal prime
    nonlocal factor
    nonlocal count
    nonlocal N
    nonlocal debugs
    N, num_list = int(stdin.readline()), list(map(int, stdin.readline().split()))
    max = 0
    for i in num_list:
        if max < i:
            max = i

    count = [0] * (5010)
    for i in num_list:
        count[i] += 1

    find_prime()
    calculate_factor(max)
    dynamic_count()

    d, overall_dist = unanem(), 0
    for i, c in enumerate(count, 0):
        if i == max + 1:
            break
        if i == 0:
            continue
        overall_dist += (count[i] - count[i - 1]) * dist[i]
    print(overall_dist - d)


main()
