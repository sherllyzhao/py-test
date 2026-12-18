# 字符串和编码互转
print('A字符串转编码')
print(ord('A'))  # 65
print('编码转字符串')
print(chr(65))  # A
# byte类型
print(b'hello')  # b'hello'
# 中文编码
print('字符串转编码')
print('中文'.encode('utf-8'))  # b'\xe4\xb8\xad\xe5\x86\x97'
print('中文'.encode('gbk'))  # b'\xd6\xd0\xce\xc4'
# print('中文'.encode('ascii'))  # 超出范围会报错
# 中文解码 转成字节再转字符串
print('编码转字符串')
print(b'\xe4\xb8\xad\xe6\x96\x87'.decode('utf-8'))  # 中文
print(b'\xd6\xd0\xce\xc4'.decode('gbk'))  # 中文
print(b'hello'.decode('ascii'))  # hello
print(b'\xe4\xb8\xad\xff'.decode('utf-8', errors='ignore'))  # 中文忽略无效字符
# 字符串长度
print('字符串长度：')
print(len('中文'))  # 2
print(len('中文'.encode('utf-8')))  # 6
# 格式化输出
print('%2d - %02d' % (3, 1))
print('%d %%' % 17) # 输出百分号
# format格式化
print('小明考了{0:.1f}分，提升了{1:.1f}%'.format(86.5, 17.1))
# f
print(f'小明考了{86.5}分，提升了{17.1}%')

s1 = 72
s2 = 85
s3 = (85 - 72) / 72 * 100
print(f'小明上次考了{s1}分，这次考了{s2}分，成绩提高了{s3:.2f}%')
