# Python 快速学习

这份文件只保留 Python 最重要、最常用的知识，目标是让你用最短时间建立可写代码的能力。

## 1. 先记住这几点

- Python 用缩进表示代码块，不用 `{}`。
- 变量不需要声明类型。
- 一切皆对象，函数、类、模块都可以被当作值处理。
- 优先写清晰代码，不要一开始追求复杂技巧。

## 2. 第一个程序

```python
print("Hello, Python")
```

运行方式：

```bash
python3 your_file.py
```

## 3. 变量与基本类型

```python
name = "Alice"      # str
age = 20            # int
height = 1.75       # float
is_student = True   # bool
nothing = None      # 空值
```

常见操作：

```python
print(type(name))
print(age + 1)
print(name.upper())
print(f"{name} is {age} years old")
```

重点：

- `=` 是赋值，不是“等于”
- `==` 才是“是否相等”
- `None` 很常见，表示“没有值”

## 4. 输入与输出

```python
name = input("请输入名字: ")
print("你好，", name)
```

注意：`input()` 得到的是字符串。

```python
age = int(input("请输入年龄: "))
print(age + 1)
```

## 5. 条件判断

```python
score = 85

if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")
```

常用判断：

```python
if age > 18 and is_student:
    print("ok")

if name == "Alice" or name == "Bob":
    print("match")

if not is_student:
    print("不是学生")
```

## 6. 循环

### `for`

```python
for i in range(5):
    print(i)
```

### `while`

```python
count = 0
while count < 3:
    print(count)
    count += 1
```

### 常用控制

```python
for i in range(10):
    if i == 3:
        continue
    if i == 7:
        break
    print(i)
```

## 7. 最重要的数据结构

### 列表 `list`

有序、可修改。

```python
nums = [1, 2, 3]
nums.append(4)
nums[0] = 100
print(nums[1])
print(nums[-1])
print(nums[1:3])
```

### 元组 `tuple`

有序、不可修改。

```python
point = (10, 20)
```

### 字典 `dict`

键值对，非常重要。

```python
user = {"name": "Alice", "age": 20}
print(user["name"])
user["age"] = 21
user["city"] = "Beijing"
```

### 集合 `set`

无序、元素唯一。

```python
nums = {1, 2, 2, 3}
print(nums)  # {1, 2, 3}
```

## 8. 字符串处理

```python
text = "hello python"

print(text.upper())
print(text.replace("python", "world"))
print(text.split())
print("py" in text)
```

最常用的是 f-string：

```python
name = "Alice"
score = 95
print(f"{name} got {score}")
```

## 9. 函数

函数是 Python 的核心能力之一。

```python
def add(a, b):
    return a + b

result = add(3, 5)
print(result)
```

带默认参数：

```python
def greet(name, msg="Hello"):
    print(f"{msg}, {name}")
```

多个返回值：

```python
def calc(a, b):
    return a + b, a - b

x, y = calc(10, 3)
```

建议：

- 一个函数只做一件事
- 参数名要清楚
- 有返回值时优先 `return`，不要只靠 `print`

## 10. 推导式

很常用，但只学最基础的。

```python
nums = [1, 2, 3, 4]
squares = [x * x for x in nums]
evens = [x for x in nums if x % 2 == 0]
```

## 11. 异常处理

```python
try:
    num = int(input("请输入数字: "))
    print(10 / num)
except ValueError:
    print("输入不是数字")
except ZeroDivisionError:
    print("不能除以 0")
```

什么时候用异常：

- 用户输入可能出错
- 文件可能不存在
- 网络/接口调用可能失败

## 12. 文件读写

```python
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("hello")
```

```python
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)
```

重点：

- 用 `with open(...)`，它会自动关闭文件
- 文本文件通常加 `encoding="utf-8"`

## 13. 模块与导入

```python
import math
print(math.sqrt(16))
```

```python
from datetime import datetime
print(datetime.now())
```

你自己写的 `.py` 文件也可以被导入。

## 14. 类与对象

先只学最基础版本。

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name} is barking")

dog = Dog("Buddy")
dog.bark()
```

理解这几个词就够了：

- 类：模板
- 对象：类创建出来的实例
- `self`：当前对象本身
- `__init__`：初始化方法

如果你还在初学阶段，函数比类更重要。

## 15. 常用标准库

最值得先学的几个：

- `math`：数学
- `random`：随机数
- `datetime`：日期时间
- `os`：操作系统相关
- `json`：处理 JSON 数据

示例：

```python
import random
print(random.randint(1, 10))
```

```python
import json

data = {"name": "Alice", "age": 20}
text = json.dumps(data, ensure_ascii=False)
print(text)
```

## 16. 最常见的 Python 风格

- 变量名用小写加下划线：`user_name`
- 常量通常全大写：`MAX_SIZE = 100`
- 函数名也常用小写加下划线：`get_user_info`
- 类名用驼峰：`StudentInfo`

## 17. 必须避免的初学错误

- 把 `=` 和 `==` 混淆
- 忘记 `input()` 得到的是字符串
- 缩进不一致
- 修改了不该修改的数据类型，比如把字符串当数字用
- 函数里只 `print` 不 `return`
- 列表和字典的方法记混

## 18. 你真正需要掌握的学习顺序

按这个顺序学最快：

1. 变量、输入输出
2. `if`、`for`、`while`
3. 列表、字典、字符串
4. 函数
5. 文件读写、异常
6. 模块
7. 类

## 19. 三个小练习

### 练习 1：判断奇偶

输入一个整数，输出它是奇数还是偶数。

```python
num = int(input())
if num %2 == 0:
  print("偶数")
else:
  print("奇数")

```

### 练习 2：求列表最大值

给定：

```python
nums = [3, 7, 2, 9, 5]
```

输出最大值。

### 练习 3：统计单词次数

给定一句话：

```python
text = "apple banana apple orange banana apple"
```

用字典统计每个单词出现次数。

## 20. 一段综合示例

```python
def count_words(text):
    result = {}
    for word in text.split():
        result[word] = result.get(word, 0) + 1
    return result


text = "apple banana apple orange banana apple"
counts = count_words(text)
print(counts)
```

这段代码同时用到了：

- 函数. def
- 字典 {}
- 循环
- 字符串切分. split

## 21. 学完这份文件后该做什么

如果你只想快速具备实战能力，下一步直接做这几类小项目：

- 命令行计算器
- 待办事项列表
- 批量重命名文件
- 读取 JSON 并处理数据
- 爬虫基础

## 22. 一句话总结

真正最重要的不是“记住所有语法”，而是熟练使用这 5 个东西：

- 条件判断
- 循环
- 列表/字典
- 函数
- 文件与异常处理

掌握这些，你已经能写出大量实用 Python 程序。
