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