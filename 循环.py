names = ['Michael', 'Bob', 'Tracy']
for name in names:
    print(name)

# 生成特定长度的数组
rangeFive = range(5)
print(rangeFive)
list = list(rangeFive)
print(list)

sum = 0
for item in list:
    sum += item
print(sum)

# while
sum = 0
n = 99
while n > 0:
    sum = sum + n
    n = n - 2
print(sum)

L = ['Bart', 'Lisa', 'Adam']
for l in L:
    print('hello,', l)

# break跳出循环
m = 1
while m <= 100:
    if m > 10: # 当n = 11时，条件满足，执行break语句
        break # break语句会结束当前循环
    print(m)
    m = m + 1
print('END')

# continue
o = 0
while o < 10:
    o = o + 1
    if o % 2 == 0: # 如果n是偶数，执行continue语句
        continue # continue语句会直接继续下一轮循环，后续的print()语句不会执行
    print(o)
