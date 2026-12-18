classmates = ['Michael', 'Bob', 'Tracy']
# print('len：', len(classmates))
print('第一个：', classmates[0])
print('最后一个：', classmates[-1])
classmates.append('Adam')
classmates.insert(1, 'Jack')
print('在第二个插入Jack：', classmates)
# 删除最后一个
classmates.pop()
# 删除第二个
print('要删除的', classmates.pop(1))
# 替换
classmates[2] = 'Sarah'
print(classmates)

# 元组 tuple一旦初始化就不能修改
classmatesTuple = ('Michael', 'Bob', 'Tracy')
t = (1)
print(t)
t1 = (1,)
print(t1)
# 嵌套的list是可以变的
t2 = (1, 2, [3, 4])
t2[2][0] = 5
t2[2][1] = 6
print(t2)

L = [
    ['Apple', 'Google', 'Microsoft'],
    ['Java', 'Python', 'Ruby', 'PHP'],
    ['Adam', 'Bart', 'Bob']
]
print('Apple', L[0][0])
print('Python', L[1][1])
print('Bob', L[2][2])
