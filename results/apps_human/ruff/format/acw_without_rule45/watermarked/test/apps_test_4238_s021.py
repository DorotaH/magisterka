def multiple_of_nine():
    # 入力
    N = int(input())
    # 処理
    return "Yes" if N % 9 == 0 else "No"


result = multiple_of_nine()
print(result)
