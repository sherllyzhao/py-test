from functools import reduce


def fun1(x):
    return x * x

list1 = map(fun1, [1,2,3]) # 结果作为新的Iterator返回
print(list(list1))

def add(x, y):
    return x + y
list2 = reduce(add, [1, 3, 5, 7, 9])
print(list2)

def normalize(name):
    if not name:
        raise TypeError('请输入名称')
