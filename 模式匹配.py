age = 15

# 第一个case x if x < 10表示当age < 10成立时匹配，且赋值给变量x，第二个case 10仅匹配单个值，第三个case 11|12|...|18能匹配多个值，用|分隔。
match age:
    case x if x < 10:
        print(f'< 10 years old: {x}')
    case 10:
        print('10 years old.')
    case 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18:
        print('11~18 years old.')
    case 19:
        print('19 years old.')
    case _:
        print('not sure.')

args = ['gcc', 'hello.c', 'world.c']
# args = ['clean']
# args = ['gcc']

match args:
    # 如果仅出现gcc，报错:
    case ['gcc']:
        print('gcc: missing source file(s).')
    # 出现gcc，且至少指定了一个文件:
    case ['gcc', file1, *files]:
        print('gcc compile: ' + file1 + ', ' + ', '.join(files))
    # 仅出现clean:
    case ['clean']:
        print('clean')
    case _:
        print('invalid command.')

# match 的核心用途不是替代简单的 switch，而是做结构化模式匹配：它能检查数据的“形状”（是列表还是字典、包含哪些键、是什么类型），并在匹配的同时把数据里的部分值提取到变量里。它和传统 switch 的区别，就像“检查一个值等不等于某几个常量”和“检查一个数据结构长什么样并拆开它”的区别。

# match data:
    # case {"type": "user", "name": str(name), "age": int(age)}:
        # return f"用户：{name}，{age} 岁"
    # case {"type": "order", "id": int(id), "amount": float(amount)}:
        # return f"订单 #{id}：${amount}"
    # case _:
        # return "未知格式"
