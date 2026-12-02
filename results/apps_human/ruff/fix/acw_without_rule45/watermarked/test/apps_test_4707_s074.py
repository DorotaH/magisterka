s1, s2, s3 = map(int, input())

number_list = [s1, s2, s3]

counter = sum(bool(number_list[i] == 1)
          for i in range(len(number_list)))
print(counter)
