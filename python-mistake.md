# 前八节

1.Python不需要提前声明变量类型，变量类型是动态的，可以在运行时改变。

2.Python变量本质是对变量的引用

3.创建新的引用

```Python
a = [1,2,3]
b = a
b = [3,4] #将 b 重新绑定到新列表，不会改变 a 的引用
print(a)
#[1,2,3]

```

4.循环与else

```python
for i in range(5):
    if i == 3:
        break
else:
    print("循环正常结束")

print("程序结束")
```

else 与 for 同级，循环正常结束才会输出"循环正常结束"

5.默认参数只在函数定义时创建一次

```python
def add_item(item, items=[]):
    items.append(item)
    return items

a = add_item(1)
b = add_item(2)
c = add_item(3, [])

print(a) #[1]
print(b) #[1,2]
print(c) #[3]
print(a is b) #TRUE,a 和 b 不只是内容相同，它们实际上引用的是同一个列表对象。
```

6.字典的键不能重复

当同一个键出现多次时，后面的值覆盖前面的值。

```python
data = {"a": 1, "b": 2, "a": 3}
print(data) # {"a": 3, "b": 2}
```

7.

```python
import calculator

value = 200

print(calculator.value)
print(value)
```

这里存在两个独立的命名空间：

- calculator.value：属于 calculator 模块。
- value：属于 main 模块。
  
```python
from calculator import value
```

将 calculator 模块中的 value 对象绑定到当前模块的名字 value 上,不会改变 calculator.value。

```python
# calculator.py
numbers = [1, 2, 3]
```

```python
# main.py
import calculator
from calculator import numbers

numbers.append(4)

print(numbers) #[1, 2, 3,4]
print(calculator.numbers) #[1, 2, 3,4]
```

```python
import calculator
from calculator import numbers

numbers = [7, 8, 9]

print(numbers) #[7, 8, 9]
print(calculator.numbers) #[1, 2, 3]
```

|操作|作用|是否影响原模块|
|----|----|----|
|numbers.append(4)|修改原列表对象|是|
|numbers = [7, 8, 9]|让变量名指向新列表|否|

8.编程练习 [前八章](./first8.py)

#### 01
去重并排序:

```python
unique_prices = sorted(set(prices))
```

筛选价格大于等于100的元素,使用列表推导式,而不是遍历中删除元素，可能导致某些元素被跳过。

```python
filtered_prices = [price for price in unique_prices if price >= 100]
```

#### 02 定义完函数要调用

```python
result = analyze_scores(scores)
print(result)

passed = sum(1 for score in scores if score >= 60)
```

# 异常

```python
try:
    int("abc")
except ValueError as e:
    print(type(e).__name__)
```
正常输出：
```python
ValueError
```
- e：捕获到的异常对象。 #invalid literal for int() with base 10: 'abc'
- type(e)：获取异常对象所属的类型。 #<class 'ValueError'>
- type(e).__name__：获取类型名称，结果是字符串 "ValueError"。

# W3CHOOL

1. 返回字符串中第一个字符的正确语法 **x = "Hello"[0]**
2. 在 Python 中输出变量或对象类型的正确语法 **print(type(x))** 
3. 返回大写形式的字符串 **upper()**  
4. 去除首尾空白
   **strip()**

# test.sanfoundry.com

1.complex number 复数

complex() ,或者j和J结尾

2.字符串格式化

|符号|含义|
|----|----|
|%d|整数格式化|
|%f|浮点数格式化|
|%s|字符串格式化|
|%5d|整数占据至少 5 个字符宽度，默认**右**对齐|
|%**-5d**|整数占据至少 5 个字符宽度，**左**对齐|

**多出来的字符宽度是用空格补齐，而不是0**

```python
x=34
print("%f"%x) #默认6位小数
```

Python 旧式 % 字符串格式化：宽度、精度、对齐和填充

```python
>>> x = 3.3456789
>>> print('%-6.2f | %05.2f | %+06.1f' % (x, x, x))
3.35   | 03.35 | +003.3
```

|符号|作用|
|----|----|
|-|左对齐|
|+|强制显示正负号|
|0|使用零填充|
|6|最小字符宽度|
|.2|保留两位小数|
|f|浮点数格式|

3.指数运算

```python
>>> 2**2**3
256
>>> (2**2)**3
64
```

4.符号运算
- `&`：两位都为 1 才得 1（像交集，and）
- `|`：任一位为 1 就得 1（像并集，或运算）
- `^`：两位不同才得 1,亦或
  
机器存储的是二进制，所以我们计算的时候要把十进制变为二进制来计算

```python
>>> 12&15
12
```

5.变量命名不能以数字开头

6.**0x35**

   ```python
   >>> 0x35
   #3化为二进制，5化为二进制，再合起来为0011 0101
   ```

7.翻转符号~

```python
>>> ~100
-101
>>> ~-1
0
```

8.左移右移符号

```python
a=2 #0010
a<<2 #二进制a的1向左移两个 1000
a>>2 #二进制a的1向右移两个
```

9.round()

**四舍五入**
小数部分正好是0.5是，向最近的偶数靠近

10.bin()

将十进制转化为二进制

```python
>>> bin(4)
0b0100
>>> bin(4)+bin(8)
0b01000b1000
```

11.字典 d[x]输出value

```python
d = {0:'a',1:'b',2:'c'}
for x in d.keys():
    print(d[x])
#输出 a b c 
```

12.空格细节

```python
x+=1
x += 1
x + = 1 #报错，+和=之间不能有空格
#今日忙碌，早出晚归，续火花
```

