def main():
    NUMBERS = [str(i) for i in range(1, 10)]
    num = input()
    result = ''
    if num in NUMBERS:
        return 1
    if len(num) == 1 + num.count('0'):
        return int(str(int(num[0]) + 1) + num[1:]) - int(num)
    return int(str(int(num[0]) + 1) + '0' * (len(num) - 1)) - int(num)


print(main())
