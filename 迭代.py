from collections.abc import Iterable

# 判断是否可迭代
print('abc是否可迭代', isinstance('abc', Iterable))

for index, value in enumerate(['a', 'b', 'c']):
    print(index, value)

for key, value in enumerate({'a': 'a', 'b': 'b', 'c': 'c'}):
    print(key, value)

for key in {'a': 'a', 'b': 'b', 'c': 'c'}:
    print(key)

for key, value in {'a': 'a', 'b': 'b', 'c': 'c'}.items():
    print(key, value)

def findMinAndMax(L):
    if not isinstance('abc', Iterable):
        raise TypeError('不可迭代')
    if not len(L):
        return None, None
    minNum = L[0]
    maxNum = L[0]
    for value in L:
        minNum = min(minNum, value)
        maxNum = max(maxNum, value)
    return minNum, maxNum

print(findMinAndMax([]))
print(findMinAndMax([7]))
print(findMinAndMax([7, 1]))
print(findMinAndMax([7, 1, 3, 9, 5]))
