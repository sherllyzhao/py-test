# 所以，如果列表元素可以按照某种算法推算出来，那我们是否可以在循环的过程中不断推算出后续的元素呢？这样就不必创建完整的list，从而节省大量的空间。在Python中，这种一边循环一边计算的机制，称为生成器：generator。
L = (x for x in range(10))
print(L)
first = next(L)
print(first)
second = next(L)
print(second)
for value in L:
    print(value)

def fib(max):
    n, a, b = 0, 0, 1
    while n < max:
        # print(b)
        yield b
        a, b = b, a + b
        n = n + 1
    return 'done'
fibNum = fib(10)
# 在每次调用next()的时候执行，遇到yield语句返回，再次执行时从上次返回的yield语句处继续执行，相当于可以一直next，不会创建新的对象，没执行一次fib()，生成一次新对象
print(next(fibNum))

# 无法拿到done的输出
for x in fib(10):
    print(x)

print('=========================')

def triangles():
    row = [1]
    while True:
        yield row
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]

n = 0
results = []
for t in triangles():
    results.append(t)
    n = n + 1
    if n == 10:
        break
print(results)
# 逐行/逐块读大文件，避免一次读进内存
# 分页拉取 API / 数据库游标
# 惰性流水线/ETL 过滤转换
# 无限序列
#
# 延迟计算：不调用就不干活；
# 省内存：不把全部结果放列表；
# 保留状态：暂停后继续；
# 可组合：yield from、生成器表达式形成管道；
# 支持无限流：按需取多少算多少。
