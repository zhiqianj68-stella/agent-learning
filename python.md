## 编码方式
计算机读取/输出文本的方式，计算机和人类之间的一套文字翻译规则。
```python
encoding="utf-8"
```
- set字符编码：定义有哪些字符
- encoding:字符编号如何转化为字节

## 交互模式
### 变量
上次输出的表达式会赋给变量 _
```python
>>> a=4
>>> a*5
20
>>> 3+_
23
```
### 文本
- 用" "或' '表示
要标示引号本身，用 \' 转义
print()函数打印会省略引号

- 如果不希望前置\的字符转义为特殊字符，在引号前添加 r 即可
```python
print('C:\this\name')  # 这里 \t 表示制表符，\n 表示换行符
C:      his
ame
print(r'C:\this\name')  # 请注意引号前的 r
C:\this\name
```
- 字符串内跨多行，使用三重引号: """...""" 或 '''...'''
- 字符串拼接： * + ''''
- 变量拼接不能用'',要用+
- 索引、切片，[] #索引越界会报错
- 字符串不能修改是immutable  #三重引号: """...""" 或 '''...'''
  
### 列表
- 列表可修改，mutable 类型
- 简单赋值不会复制数据，会引用原先列表，影响最初列表。要想不影响最初列表，使用浅拷贝[:]
```python
>>> a=[1,2,3]
>>> b=a
>>> b[-1]=4
>>> a
[1,2,4]

>>> b = a[:]
>>> b=a
>>> b[-1]=4
>>> a
[1,2,3]
>>> b
[1,2,4]
```
为切片赋值可以改变列表大小，甚至清空整个列表

## 更多控制流工具
### if，for():del
```python
# 创建示例多项集
users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

# 策略：迭代一个副本
for user, status in users.copy().items():
    if status == 'inactive':
        del users[user]

# 策略：创建一个新多项集
active_users = {}
for user, status in users.items():
    if status == 'active':
        active_users[user] = status
```
### range()
内置函数 range() 用于生成等差数列
```python
>>> for i in range(5):
    print(i)
0,1,2,3,4

range(start（可省）,end,步伐（可省）)
>>> list(range(5,10))
[5,6,7,8,9]
>>> list(range(0,10,3))
0,3,6,9
```

### match()
```python
def error(status):
    match status:
        case 400:
            return "Bad"
        case 404:
            return "Not found"
        case 401 | 402:
            return "Not allowed"

import enum from Enum #导入enum模块的Enum库
class Color(Enum):
    Red=0
    Green=1
    Black=2

color=Color(input("enter your choice of red,green,black"))
```

### strip()
`strip()` 是 Python 字符串（`str`）的内置方法。默认去掉：空格、制表符 `\t`、换行 `\n`、回车 `\r` 等.还可以传参数，指定要删掉哪些字符：
```python
weapon = "--bow--"
print(weapon.strip("-"))  # 输出 "bow"
```
- `.strip()`：两头删
- `.lstrip()`：只删左边
- `.rstrip()`：只删右边

### 定义函数
```python
>>> def fib(n):
    """ 
    文档字符串，也称为 docstring
    """#可以被 Python 自动识别和读取

>>> print(fib._doc_)
文档字符串，也称为 docstring
```
- Local Enclosing Global Built-in (局部、外层函数、全局、内置变量或函数)
- 不建议在函数内部直接给全局变量赋值
```pyhton
count = 10

def test():
    count = 20
    print(count)

test()
print(count)
```
输出
```python
20
10
```
Python 在函数内部遇到赋值语句时，默认将这个变量视为局部变量。

- 如果想在函数内修改全局变量，使用global
- 如果想修改外层函数的变量，使用nonlocal
```python
count = 10

def test():
    """
    修改全局变量
    """
    global count
    count = 20

test()
print(count)

def outer():
    """
    修改外部函数变量
    """
    count = 10

    def inner():
        nonlocal count
        count = 20

    inner()
    print(count)

outer()
```
- Python 的参数传递机制更准确地说是共享对象传递（Call by Sharing），也常称为对象引用传递。
- append() 尾部加入一个元素，即使是加入一个列表，列表也是以元素的形式整体添加
- extend() 逐个添加
```python
>>> a=[1,2,3]
>>> a.append([4,5])
[1,2,3,[4,5]]
>>> a.extend([4,5])
[1,2,3,4,5]
```
- return 语句返回函数的值。return 语句不带表达式参数时，返回 None
- 默认参数在函数定义时求值，只求值一次。
```python
i = 5

def f(arg=i):
    print(arg)

i = 6

f()    # 5
f(10)  # 10
f()    # 5
```
arg=i：定义函数时就确定默认参数值。
```python
i = 5

def f():
    print(i)

i = 6 
f() #6
```
 默认值只计算一次。默认值为列表、字典或类实例等可变对象时，会产生与该规则不同的结果。
```python
def f(a, L=[]):
    L.append(a)
    return L

print(f(1)) #[1]
print(f(2)) #[1,2]
print(f(3)) #[1,2,3]
```
不想在后续调用之间共享默认值时，应以如下方式编写函数：
```python
def f(a, L=None):
    if L is None:
        L = []
    L.append(a)
    return L
```
- 关键字参数
```python
def cheeseshop(kind, *arguments, **keywords):
```
| 参数 | 含义 | 接收什么 |
|---|---|---|
| `kind` | 普通参数 | 一个指定的值 |
| `*arguments` | 可变位置参数 | 多个位置参数，打包成元组 |
| `**keywords` | 可变关键字参数 | 多个关键字参数，打包成字典 |

| 数据结构 |访问方式 | 是否可修改 | 形式 |
|---|---|---|---|
|list 列表|索引|是| [1,2,3]
|tuple 元组|索引|否| (1,2,3)
|dict 字典|键key|是| {'name':'小明','age':8}

### contact()
contact(*args, sep="/"),用/连接

### 解包实参列表
```python
list(range(3, 6))            # 附带两个参数的正常调用
[3, 4, 5]
args = [3, 6]
list(range(*args))            # 附带从一个列表解包的参数的调用
[3, 4, 5]
```
### Lambda 表达式
用于创建小巧的匿名函数
```python
def make_incrementor(n):
    return lambda x: x + n

f = make_incrementor(42)
f(0)

f(1)
```

### 编程风格
[PEP8](a=https://peps.python.org/pep-0008/)
- 命名规范
  
|对象|命名方式|示例|
|---|---|---|
|类（Class）|UpperCamelCase|StudentInfo|
|函数（Function）|lowercase_with_underscores|calculate_price()|
|方法（Method）|lowercase_with_underscores|get_name()|
|变量（Variable）|lowercase_with_underscores|student_name|
|常量（Constant）|全大写，下划线分隔|MAX_SIZE|

- 类的方法中，第一个参数通常命名为 self
```python
class StudentInfo:

    def get_name(self):
        return "小明"
```
- 空行：函数和类之间两个空行
- ASCII字符
  
ASCII 是一套给英文字母、数字、基础符号分配编号的编码表。一共 128 个字符（编号 0～127）。**不包含中文、日文、希腊字母等**

## 数据结构
list.pop(index) 如没有制定index,删除最后一个元素并返回被删除的元素
list.sort() 排序
list.reverse() 翻转列表的元素
list.copy() 浅拷贝
```python
>>> a=[2,3]
>>> b=a.copy()
>>> b
[2, 3]
>>> b.insert(2,5)
>>> b
[2, 3, 5]
>>> a
[2, 3]
```

insert, remove 或 sort 等仅修改列表的方法都不会打印返回值 -- 它们返回默认值 None。

### 用列表实现堆栈
先进后出
### 用列表实现队列
先进先出
使用 collections.deque，可以快速从两端添加或删除元素。
```python
from collections import deque
queue = deque(["E","j","m"])
queue.append("T") #加在右侧
queue.appendleft("Y") #加在左侧
queue.extendleft("Z") #加在左侧
queue.popleft() #把最左侧的元素拿走
rotate(n=1, /) #向右循环移动 n 步。 如果 n 是负数，就向左循环。
```
### 列表推导式
- for循环
- ```python
    squares = list(map(lambda x: x**2, range(10)))
    ```
    等价于
    ```python
    squares = [x**2 for x in range(10)]
    ```
- 简洁的写法
    ```python
    [(x, y) for x in [1,2,3] for y in [3,1,4] if x != y]
    ```
- 平铺嵌套列表
    ```python
    vec = [[1,2,3], [4,5,6], [7,8,9]]
    [num for elem in vec for num in elem]
    [1, 2, 3, 4, 5, 6, 7, 8, 9]
    ```
- 倒置矩阵，行列对换
    ```python
    matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    ]
    [[row[i] for row in matrix] for i in range(4)]
    #输出 [[1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]]

    list(zip(*matrix))
    #输出[(1, 5, 9), (2, 6, 10), (3, 7, 11), (4, 8, 12)]
    ```
- **zip()** : 行列对换
### 解包
`*`用于解包可迭代对象

- 解包的是对象的key
```python
x = [[1, 2, 3], 'cat', {'spam': 'eggs'}]
[*element for element in x]
```
### del
可用于切片,也可直接删除整个
```python
>>> a = [-1, 1, 66.25, 333, 333, 1234.5]
>>> del a[2:4]
>>> a
[-1, 1,33, 1234.5]
```

### 元组
- (),输出必须有括号，输入可有可无，大部分都有。跟列表比，不可变，可以用来存储出生年月日、学号等不可变的常量

- 构造 0 个或 1 个元素的元组比较特殊：为了适应这种情况，对句法有一些额外的改变。用一对空圆括号就可以创建空元组；只有一个元素的元组可以通过在这个元素后添加逗号来构建（圆括号里只有一个值的话不够明确）。丑陋，但是有效。例如：
    ```python
    empty = ()
    singleton = 'hello',    # <-- 注意末尾的逗号
    len(empty)
    0
    len(singleton)
    1
    singleton
    ```
### 集合
集合是由**不重复元素**组成的无序多项集。 基本用法包括成员检测和消除重复元素**set()**。 集合**无序**，打印的结果可能不符合预期顺序。集合的数学运算
```python
a = set('abracadabra')
b = set('alacazam')
a | b         # 存在于 a 或 b 中或两者中皆有的字母,全集
{'a', 'c', 'r', 'd', 'b', 'm', 'z', 'l'}
a & b         # 同时存在于 a 和 b 中的字母，交集
{'a', 'c'}
a ^ b         # 存在于 a 或 b 中但非两者中皆有的字母，全集-交集
{'r', 'd', 'b', 'm', 'z', 'l'}
```
### 字典
**键值对**的集合，字典的键是唯一的
直接下标提取不存在的键的值会引发KeyError,建议用`get()`

`list(d)` 操作，返回该字典中所有键的列表
`sorted(d))`排序
是否存在，用`in`
`dict()` 构造函数可以直接用键值对序列创建字典：
```python
>>> dict([('sape', 4139), ('guido', 4127), ('jack', 4098)])
{'sape': 4139, 'guido': 4127, 'jack': 4098}
>>> dict(sape=4139, guido=4127, jack=4098)
{'sape': 4139, 'guido': 4127, 'jack': 4098}
```
### 循环的技巧
字典循环，同时出现key和value：` 参数.items() `

列表循环，同时出现索引和元素：` enumerate(参数) `
```python
for a,b in enumerate(k):
    print(a,b)
```

一般来说，在循环中修改列表的内容时，创建新列表比较简单，且安全。创建一个空的列表

### 深入条件控制
| 知识点 | 核心作用 |
|---|---|
| `in` / `not in` | 成员检测 |
| `is` / `is not` | 对象身份比较 |
| 链式比较 | 连续比较多个条件 |
| `and` / `or` / `not` | 布尔逻辑运算 |
| 短路运算 | 满足条件后停止求值 |
| 非布尔值返回 | `and`、`or` 返回实际操作数 |
| `:=` | 表达式中赋值 |
## 模块
### 脚本
文本编辑器代替解释器，**执行文件中的输入内容**。随着程序越来越长，为了方便维护，最好把脚本拆分成多个文件。

好处：不同程序调用同一个函数时，不用把函数定义复制到各个程序。

将函数写在一个.py文件，要用的时候，在该目录打开终端（**Shift+右键**），打开终端，进行
```python
import fibo
fib=fibo.fib

或者
from fibo import fib,fib1 #一步到位载入模块

可以导入模块内定义的所有名称：#一般情况下，不建议从模块或包内导入 *，因为，这项操作经常让代码变得难以理解。
from fibo import *

```
在引入后面加入 `as`重命名
### 模块详解
从 `.pyc` 文件读取的程序不比从 `.py` 读取的执行速度快，.pyc 文件只是加载速度更快。
### 标准模块
给一些虽并非语言核心但却内嵌的操作提供接口：效率、给操作系统基础操作例如系统调用提供接口

`sys`模块被内嵌到每一个python解释器中

变量 `sys.path` 是字符串列表，用于确定解释器的模块搜索路径。
### dir() 函数
内置函数 dir() 用于查找模块定义的名称。返回结果是经过排序的字符串列表
- `dir(某个模块)`：**只看这一个模块里面有什么名字**，不是列出系统全部模块。
- `dir()` 不能获取 Python 全部已安装模块的列表
- `dir()` 主要用于交互式调试，输出是方便人查看的名称集合，不一定完整精确；它不会扫描磁盘去找所有模块。
- 
    ```python
    mod.py
    pi = 3.1415926

    def sin(x):
        return x

    def cos(x):
        return x

    class Circle:
        pass
    ```

    ```python
    import mod
    print(dir(mod))
    ```

    输出：

    ```python
    ['Circle', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'cos', 'pi', 'sin']
    ```

    - `pi`、`sin`、`cos`、`Circle`：是**你自己写进去的名字**，常量、函数、类；
    - 一堆带双下划线 `__xxx__` 的：是 Python 自动给这个模块加上的内置元信息，不是你手动写的。
- `dir(mod)` 的作用就是：列出模块 `mod` 这个对象上所有可以访问的属性名称。

### 包

#### 省事导入，一次导入多个

```python
__all__ = ["echo", "surround", "reverse"]
from sound.effects import *
#只导入了上面三个模块
```

#### 相对导入

`.` = 当前所在包；`..` = 往上一层包；不能跨到包外面。
```python
1. from . import echo
# . 代表【当前这个文件所在的包】：也就是 sound.effects
# 等价于 from sound.effects import echo

2. from .. import formats
# .. 代表【上一级包】：sound（effects 的父包）
# 等价于 from sound import formats

3. from ..filters import equalizer
# .. → sound，然后进到 filters 子包，导入 equalizer
# 等价于 from sound.filters import equalizer

```

## 输入输出

### 输出

####  格式化字符串字面值

要在字符串开头的引号/三引号前添加 f 或 F 。通过 {expression} 表达式，把 Python 表达式的值添加到字符串内。Python 表达式。

```python
year = 2016
event = 'Referendum'
f'Results of the {year} {event}'
```
str() 函数返回供人阅读的值，repr() 则生成适于解释器读取的值

```python
s = 'Hello, world.'
str(s)
'Hello, world.'
repr(s)
"'Hello, world.'"
```

#### 字符串的 format() 方法

花括号中的数字表示传递给 str.format() 方法的对象所在的位置。

str.format() 方法中使用关键字参数名引用值。

```python
>>> print('We are the {} who say "{}!"'.format('knights', 'Ni'))
>>> print('We are the {0} who say "{1}!"'.format('knights', 'Ni'))
We are the knights who say "Ni!"

>>> print('We are the {1} who say "{0}!"'.format('knights', 'Ni'))
We are the Ni! who say "knights"

>>> print('This {food} is {adjective}.'.format(
      food='spam', adjective='absolutely horrible'))
This spam is absolutely horrible.
#上面的位置参数和关键词参数可以组合使用
```

可以通过将 table 字典作为采用 ** 标记的关键字参数传入来实现。

```python
>>> table = {'Sjoerd': 4127, 'Jack': 4098, 'Dcab': 8637678}
>>> print('Jack: {Jack:d}; Sjoerd: {Sjoerd:d}; Dcab: {Dcab:d}'.format(**table))
Jack: 4098; Sjoerd: 4127; Dcab: 8637678
```

```python
{0:2d} {1:3d} {2:4d}'.format(x, x*x, x*x*x)
```

`2d`、`3d`、`4d` 是 **Python format 格式化里的格式说明符**：,：**总占位宽度（字符数）**，不够宽就左边补空格，右对齐。

### 读写文件

#### open()

```python
f = open('workfile', 'w')
```

第二个参数是描述文件使用方式字符的字符串，mode

|mode|format|
|----|----|
|r|只读（默认）|
|w|只写|
|a|打开文件并追加内容|
|r+|打开文件进行读写|

#### 处理文件对象时，最好使用 with 关键词

- 优点：子句体结束后，文件会正确关闭，不用使用 f.close() 关闭文件，释放文件资源
  
```python
with open('workfile') as f:
    read_data = f.read()

# 我们可以检测文件是否已被自动关闭。
f.closed #True
```

#### 文件对象的方法

- `f.read(size)` ，size是可选参数，省略 size 或 size 为负数时，读取并返回整个文件的内容
- `f.readline()`,从文件中读取单行数据，字符串末尾保留换行符 (\n)，只有在文件不以换行符结尾时，文件的最后一行才会省略换行符。
- `f.write(string)`
- `f.seek(offset, whence)` 可以改变文件对象的位置。通过向参考点添加 offset 计算位置；参考点由 whence 参数指定。
  
|whence 值|参考起点|
|----|----|
|0|文件开头（默认）|
|1|当前指针所在位置|
|2|文件末尾|

#### 使用 json 保存结构化数据

|JSON|Python|
|----|----|
|object -- 对象|dict|
|array|list -- 列表|
|string|str|
|number (int)|int|
|number (real)|float|
|true|True|
|false|False|
|null|None|

备注 JSON 文件必须以 UTF-8 进行编码，这是 文本文件 的默认编码格式。

## 错误与异常

### 两类错误

#### 1.语法错误 SyntaxError

解析错误，代码写错了，要加冒号没加等问题

#### 2.异常

代码语法正确，但是运行过程中出现问题。

|异常类型|常见原因|
|----|----|
|SyntaxError|语法错误|
|NameError|使用了未定义的变量|
|TypeError|操作或函数参数类型不合适|
|ValueError|类型合适，但值不合适|
|ZeroDivisionError|除数为 0|
|IndexError|列表索引越界|
|KeyError|字典中不存在对应的键|
|FileNotFoundError|文件不存在|
|AttributeError|对象没有对应属性或方法|

```python
int("hello")
#ValueError:类型对，但具体值不合适。
```

```python
"hello" + 10 
#TypeError：类型不对。
```

### 异常的处理 try...except：

```python
try:
    num = int(input("请输入一个数字："))
    result = 100 / num

except ValueError:
    print("输入的不是整数")

except ZeroDivisionError:
    print("不能输入 0")

else:
    print(f"计算结果：{result}")

finally:
    print("程序执行结束")
```

|关键字|作用|
|----|----|
|try|放置可能发生异常的代码|
|except|捕获并处理异常|
|else|没有发生异常时执行|
|finally|无论是否发生异常都会执行|

### raise：主动触发异常

```python
def check_age(age):
    if age < 0:
        raise ValueError("年龄不能小于 0")

    print(f"年龄是：{age}")


check_age(-5)
```

raise 相当于主动告诉 Python：这个输入不符合要求，应该抛出异常。

### finally 和 with：资源清理

```python
f = open("data.txt", "r")

try:
    content = f.read()
finally:
    f.close()

#更简便
with open("data.txt", "r") as f:
    content = f.read()
```

finally 和 with 确保离开代码块，文件会自动关闭

### 用注释细化异常情况

add_note()，开发者手动给异常添加一条补充说明、

```python
try:
    raise ValueError("invalid value")

except Exception as e:
    e.add_note("读取用户输入的数据时发生错误")
    raise
```

### Python 的异常继承关系可以简化为

```plain text
BaseException
├── Exception  #日常程序异常的主要基类
│   ├── ValueError
│   ├── TypeError
│   ├── ZeroDivisionError
│   └── ...
├── KeyboardInterrupt #键盘中断异常,用户想让程序停下来 ctrl+c
└── SystemExit #系统退出异常,程序主动请求结束运行
```

## 类

把一类事物共有的数据和功能组织在一起的一种方式。

### 名称和对象

```python
a=[1,2,3]
b=a
#a和b是名称，[1,2,3]是对象
```

关注可变对象类型，如list,dict,set,

### 名称管理机制

作用域访问顺序，由内到外 **LEGB**

1. L — Local（局部作用域）
   当前函数内部。
2. E — Enclosing（外层函数作用域）
   外层函数，从最近的一层开始向外寻找。
3. G — Global（全局作用域）
   当前模块的全局命名空间。
4. B — Built-in（内置作用域）
   Python 内置命名空间。
从 L 到 B 依次查找，找到名称后就停止。

### 认识类

- 类（Class）：模板、类型。
- 实例（Instance）：根据类创建出来的具体对象。

- 类变量：适合所有实例共享的数据。
- 实例变量：适合每个实例独立的数据。
- 列表、字典等可变对象，如果每个实例需要独立使用，应当放在 __init__() 中创建。
  
```python
class Student:
    def __init__(self, name, age):
        self.name = name  # 设置实例属性
        self.age = age

# 创建实例时，自动调用 __init__()
student1 = Student("小明", 20)
student2 = Student("小红", 21)

print(student1.name)  # 小明
print(student1.age)   # 20

print(student2.name)  # 小红
print(student2.age)   # 21
```

### 继承
子承父业、子承爷业


### 迭代器

for循环，Python 在幕后使用了迭代器。

```python
numbers = [1, 2, 3]

it = iter(numbers)

print(next(it))
print(next(it))
print(next(it))
```

|函数|作用|
|----|----|
|iter()|获取一个迭代器|
|next()|获取迭代器的下一个元素|

每调用一次 next()，就向后读取一个元素。当所有元素读取完毕，再调用 next() 就会引发 StopIteration 异常。

|概念|含义|示例|
|----|----|----|
|可迭代对象|可以通过 iter() 获取迭代器|list、str、dict|
|迭代器|可以通过 next() 逐个获取元素|iter(list) 的返回值|

### 生成器

#### yield 和 return 有什么区别

- return：结束函数执行，并返回结果；函数执行结束后不会继续运行。
- yield：返回一个值，并暂停函数执行，保留当前状态；下次调用 next() 时从暂停的位置继续执行。
- 包含 yield 的函数称为生成器函数，调用它会返回一个生成器对象，而不是立即执行完整函数。

#### 生成器有什么实际用途

- 节省内存：不需要一次性生成和保存所有数据，而是按需产生数据。
- 处理大量数据：例如逐条读取大型文件、处理大量记录。
- 数据流处理：可以连续产生数据，供后续程序逐步处理。

#### 常用操作

- yield：产生一个值，并暂停执行。
- next(g)：获取生成器的下一个值。
- for：可以直接遍历生成器，直到数据耗尽。
- 数据耗尽后，再调用 next() 会触发 StopIteration 异常。

#### 生成器表达式

```python
numbers = (x * x for x in range(5))
```

|对比|列表推导式|生成器表达式|
|----|----|----|
|符号|[]|()|
|结果|列表|生成器对象|
|计算|创建时生成全部元素|按需生成|
|内存|通常占用更多|通常更节省|

## 虚拟环境

目的：**给每个项目单独一套 Python 解释器 + 安装包，项目之间隔离、互不污染。**

1. 版本不一样：A 项目要 Python3.9，B 要 3.11
2. 包版本冲突：项目甲需要 `numpy==1.21`，项目乙要 `numpy==2.0`
3. 清理方便：删掉虚拟环境文件夹，所有依赖一起删掉，不会搞乱系统 Python
4. 方便迁移：导出依赖列表给别人复现环境

   ```python
   pip freeze > requirements.txt
   ```

本质：一个目录树

创建虚拟环境

```python
python -m venv tutorial-env
```

运行

```python
tutorial-env\Scripts\activate
```

## 增强式交互解释器

### IPython

Tab自动补齐，强记忆，Magic

### bPython

轻量、IDE 风格的终端 REPL，不做 notebook、没有魔法命令。

|项目|IPython|bpython|
|----|----|----|
|定位 | 全功能交互式计算环境 | 轻量好看终端 REPL|
|魔法命令 | ✅ 有 | ❌ 没有|
|Jupyter 内核 | ✅ 就是它 | ❌ 不支持|
补全 | Tab 触发，Jedi 智能补全 | 打字时实时弹出提示 + 参数列表|
|内省 | ? ?? 非常强 | 基础提示|
|回退 | 历史重跑，不是 rewind | 特色 Rewind|
|适合场景 | 数据分析、notebook、调试、benchmark | 终端快速试代码、喜欢实时提示|


## upyter（Project Jupyter）
是一套开源、面向交互式计算的生态，不是单一软件；最出名的是 “计算笔记本”，可以把代码、文字、公式、图画混在一起写、逐块运行。

Ju（Julia）+ Py（Python）+ R，最初主打这三门语言，现在支持四十多种语言。

Colab 是**托管在云端、经过二次定制的 Jupyter Notebook 环境**。

## 浮点算术

### 计算机存小数用二进制，不是十进制

✅ `0.625 = 5/8 = 1/2 + 0/4 +1/8`，分母是`2³`，可以二进制精确写出来。

❌ `0.1 = 1/10`，分母是 10，**不能写成 2 的多少次方**。

### 日常开发

判断数字是否相等，不能直接用 ==

```python
0.1+0.1+0.1 == 0.3   # False
```

1.最常用 math.isclose () 判断 “差不多相等”

```python
import math
math.isclose(0.1+0.1+0.1,0.3) # True
```

2.需要**完全精确小数运算（记账、金额）**
用内置模块 `decimal`，专门做十进制精确计算,牺牲速度换精度。

3.分数运算 fractions
```python
f1 = Fraction(1, 10)    # 1/10
f2 = Fraction('0.1')    # 字符串"0.1"，得到 1/10，推荐
f3 = Fraction(0.1)      # 不推荐！0.1 本身是 float 近似值，会带着误差进来
```