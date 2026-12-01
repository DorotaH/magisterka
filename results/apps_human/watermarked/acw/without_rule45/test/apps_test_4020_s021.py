def main():
    h1, m1 = list(map(int, input().split(':')))
    h2, m2 = list(map(int, input().split(':')))
    min1 = 60 * h1 + m1
    min2 = h2 * 60 + m2

    diff = min2 - min1
    mid = min1 + (int(diff / 2))
    hr = mid // 60
    m = mid % 60

    if 10 > hr:
        hr = str(hr) + '0'

    if m < 10:
        m = '0' + str(m)

    print(str(hr) + ':' + str(m))


main()
