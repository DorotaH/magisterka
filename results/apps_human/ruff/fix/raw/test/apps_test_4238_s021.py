def multiple_of_nine():
    # 入力
    N = int(input())
    # 処理
    if N % 9 == 0:
        return 'Yes'
    return 'No'

result = multiple_of_nine()
print(result)
