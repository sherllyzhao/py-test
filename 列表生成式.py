L = list(range(1, 11))
print(L)
# x*x
L3 = [x * x for x in L]
print(L3)
# 排列组合
L2 = [a + x for a in 'abc' for x in 'xyz']
print(L2)

d = {'x': 'A', 'y': 'B', 'z': 'C' }
L1 = [x + '=' + a for x, a in d.items()]
print(L1)

# 后面不能加else
L4 = [x for x in range(1, 11) if x % 2 == 0]
print(L4)

# 前面加else
L5 = [x if x % 2 == 0 else -x for x in range(1, 11)]
print(L5)

L6 = ['Hello', 'World', 18, 'Apple', None]
L7 = [x.lower() for x in L6 if isinstance(x, str)]
print(L7)
