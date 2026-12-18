import math

n1 = 255
n2 = 1000

n3 = hex(n1)
print(n3)

n4 = hex(n2)
print(n4)

def welcome (name) :
    if not name or name == '':
        return '没有姓名'
    else:
        return '你好，' + name

print(welcome('张三'))

# 空函数
def emptyFunc ():
    pass

emptyFunc()

def my_abs(x):
    if not isinstance(x, (int, float)):
        raise TypeError('bad operand type')
    if x >= 0:
        return x
    else:
        return -x
# my_abs('你好')

def move(x, y, step, angle=0):
    nx = x + step * math.cos(angle)
    ny = y - step * math.sin(angle)
    return nx, ny

print(move(30, 80, 20)) # 返回值是一个tuple

# 定义默认参数要牢记一点：默认参数必须指向不变对象！list会改变
def power(x, n = 2):
    if not isinstance(x, (int, float)) or not isinstance(n, int):
            raise TypeError('参数格式错误')
    if n < 0:
        raise ValueError('n 不能为负数')
    s = 1
    while n > 0:
        n = n - 1
        s = s * x
    return s

def quadratic(a, b, c):
    if not a or not b or not c:
        raise TypeError('请传入参数')
    elif not isinstance(a, (int)) or not isinstance(b, (int)) or not isinstance(c, (int)):
        raise TypeError('类型错误')
    else:
        d = math.sqrt(power(b) - 4 * a * c)
        return (-b + d) / (2 * a), (-b - d) / (2 * a)

print(quadratic(2, 3, 1))

# def add_end(L=None):
def add_end(L=[]):
    if L is None:
        L = []
    L.append('END')
    return L

add_end()
add_end()
add_end()
print(add_end())

def calc(numbers):
    sum = 0
    for n in numbers:
        sum = sum + n * n
    return sum

print(calc((1, 2, 3)))

# * 可变参数，不确定参数个数使用 参数numbers接收到的是一个tuple
def calc2(*numbers):
    sum = 0
    for n in numbers:
        sum = sum + n * n
    return sum

print(calc2(1,2,3))

list = [1, 2, 3]
print(calc2(*list))

# 可变参数允许你传入0个或任意个参数，这些可变参数在函数调用时自动组装为一个tuple。而关键字参数允许你传入0个或任意个含参数名的参数，这些关键字参数在函数内部自动组装为一个dict。请看示例：
# **extra表示把extra这个dict的所有key-value用关键字参数传入到函数的**kw参数，kw将获得一个dict，注意kw获得的dict是extra的一份拷贝，对kw的改动不会影响到函数外的extra
def person(name, age, **kw):
    print('name:', name, 'age:', age, 'other:', kw)

person('张三', 39, city = '太原', job = '前端')
obj = {'city': '太原', 'job': '前端'}
person('张三', 39, **obj)

# 必须传city和job
def person1(name, age, *, city, job):
    print(name, age, city, job)

person('张三', 39, **obj, sex = '男')
person('张三', 39, sex = '男')

def mul(*x):
    if not x:
        raise TypeError('请传入参数')
    s = 1
    for i in x:
        s *= i
    return s

print('mul(5) =', mul(5))
print('mul(5, 6) =', mul(5, 6))

def fact(n):
    if n==1:
        return 1
    return n * fact(n - 1)

print(fact(5))
# print(fact(1000))

# 尾递归是指，在函数返回的时候，调用自身本身，并且，return语句不能包含表达式。

def fact_iter(num, product):
    if num == 1:
        return product
    return fact_iter(num - 1, num * product)

def fact1(n):
    return fact_iter(n, 1)

print(fact1(1000))
