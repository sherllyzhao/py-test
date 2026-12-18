L = list(range(100))
print(L)
print('第一个到第二个', L[1:3])
print('倒数第二个到倒数第三个', L[-3:-1])
print('前三个', L[:3])
print(L[-2:])
print('前10个数，每两个取一个', L[:10:2])
print('每5取1', L[::5])
print('复制一个', L[:])
T = (0, 1, 2, 3, 4, 5)
print('tuple截取前3', T[:3])
S = 'abcdefg'
print('字符串取前三', S[:3])

def trim(str):
    if not str:
        raise TypeError('请传入字符串')
    firstStr = str[0:1]
    lastStr = str[-1:]
    if firstStr == ' ':
        str = str[1:]
        print(123)
    if lastStr == ' ':
        str = str[:-1]
    return str

print(trim(' abc '))
