d = {'Michael': 95, 'Bob': 75, 'Tracy': 85} # dic就是js对象操作都一样
# 删除
d.pop('Tracy')
print(d)
# 获取
Michael = d.get('Michael')
print(Michael)
# 和list比较，dict有以下几个特点：

# 查找和插入的速度极快，不会随着key的增加而变慢；
# 需要占用大量的内存，内存浪费多。
# 而list相反：
#
# 查找和插入的时间随着元素的增加而增加；
# 占用空间小，浪费内存很少。
#
# set set和dict类似，也是一组key的集合，但不存储value。由于key不能重复，所以，在set中，没有重复的key。和js一样
s = {1, 2, 3}
s.add(4)
s.add(5)
s.remove(4)
print(s)
s1 = set([1, 1, 2, 2, 3, 3])
print(s1)
s2 = s & s1 # 交集
print('s2', s2)
s3 = s | s1
print('s3', s3)
s4 = ['5','7','3','9']
s4.sort() # 直接修改原数组
print('s4', s4)
s5 = sorted(s4) # 这个不修改原数组
print('s5', s5)
s6 = 'aBC'
s7 = s6.replace('a', 'A')
print('s7', s7)
