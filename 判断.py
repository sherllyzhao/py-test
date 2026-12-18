age = 3
if age >= 18:
    print('成人')
elif age >= 6:
    print('青年')
else:
    print('小孩')

birthStr = input('生日：')
birth = int(birthStr)
if birth < 2000:
    print('00前')
else:
    print('00后')

height = 1.75
weight = 80.5
bmi = weight / (height * height)
print(bmi)
# &&用 and or not
if bmi < 18.5: print('过轻')
elif 25 > bmi >= 18.5: print('正常')
elif 28 > bmi >= 25: print('过重')
elif 32 > bmi >= 28: print('肥胖')
else: print('严重肥胖')

# if age >= 18:
#     pass
