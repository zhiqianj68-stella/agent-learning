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