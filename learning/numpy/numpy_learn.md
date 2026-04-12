# NumPy 快速学习

这份文档只保留 NumPy 最核心、最常用、最值得先掌握的知识，目标是让你尽快具备使用 NumPy 处理数组和数值计算的能力。

如果你学 Python 是为了数据分析、机器学习、科学计算，那么 NumPy 是必须熟悉的基础库。

## 1. NumPy 是什么

NumPy 是 Python 中最核心的数值计算库，最重要的对象是：

- `ndarray`：多维数组

NumPy 的主要用途：

- 高效存储和处理数值数据
- 做数组运算
- 做矩阵计算
- 做统计分析
- 作为 Pandas、Matplotlib、Scikit-learn 等库的基础

一句话理解：

NumPy 就是“更适合做数值计算的数组工具”。

## 2. 为什么要学 NumPy

因为 Python 原生 `list` 不适合大规模数值计算。

例如：

```python
nums = [1, 2, 3]
```

如果你想给每个元素都加 10，原生列表不方便批量运算。

而 NumPy 可以：

```python
import numpy as np

arr = np.array([1, 2, 3])
print(arr + 10)
```

输出：

```python
[11 12 13]
```

这就是 NumPy 的核心优势之一：向量化运算。

## 3. 标准导入方式

```python
import numpy as np
```

这是固定写法，必须熟悉。

## 4. 创建数组

### 从列表创建

```python
import numpy as np

arr = np.array([1, 2, 3, 4])
print(arr)
```

二维数组：

```python
arr2 = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(arr2)
```

### 常见创建方式

```python
np.zeros((2, 3))      # 全 0
np.ones((2, 3))       # 全 1
np.full((2, 3), 9)    # 全部填 9
np.arange(0, 10, 2)   # 类似 range （起始值，终止值，步长）终止值不包含在结果中
np.linspace(0, 1, 5)  # 等间隔生成 array([0, 0.25, 0.5 , 0.75, 1])
np.eye(3)             # 单位矩阵 对角线为1，其余为0的矩阵
```

最常用的是：

- `np.array()`
- `np.arange()`
- `np.zeros()`
- `np.ones()`
- `np.linspace()`

## 5. 数组的基本属性

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.ndim)    # 维度数 2
print(arr.shape)   # 形状 (2,3)
print(arr.size)    # 元素总数 6
print(arr.dtype)   # 数据类型 int64
```

这是你拿到数组后最先该看的信息。

## 6. 常见数据类型

```python
arr = np.array([1, 2, 3], dtype=np.float64)
print(arr.dtype)
```

常见类型：

- `int32`
- `int64`
- `float32`
- `float64`
- `bool`

类型转换：

```python
arr = arr.astype(np.int32)
```

## 7. 索引与切片

### 一维数组

```python
arr = np.array([10, 20, 30, 40, 50])

print(arr[0])
print(arr[-1])
print(arr[1:4])
```

### 二维数组

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(arr[0, 1])     # 第 1 行第 2 列
print(arr[1:, :2])   # 后两行，前两列
```

牢记：

- 一维：`arr[i]`
- 二维：`arr[row, col]`

## 8. 数组运算

NumPy 最核心的能力就是数组整体运算。

```python
arr = np.array([1, 2, 3])

print(arr + 1)
print(arr * 2)
print(arr / 2)
print(arr ** 2)
```

两个数组之间也可以运算：

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a + b)
print(a * b)
```

这些运算默认都是逐元素进行。

## 9. 广播机制

广播是 NumPy 必须理解的重点。

```python
arr = np.array([1, 2, 3])
print(arr + 10)
```

这里 `10` 会自动“广播”到数组每个元素。

二维例子：

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr + np.array([10, 20, 30]))
```

结果相当于每一行都加上 `[10, 20, 30]`。

你只要先记住：

- 形状兼容时，NumPy 会自动扩展较小数组
- 广播让你不用写循环

## 10. 条件筛选

```python
arr = np.array([10, 20, 30, 40, 50])

print(arr > 25)
print(arr[arr > 25])
```

二维筛选：

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr[arr > 3])
```

这会返回满足条件的一维结果。

## 11. 常用统计函数

```python
arr = np.array([1, 2, 3, 4, 5])

print(arr.sum())
print(arr.mean())
print(arr.max())
print(arr.min())
print(arr.std())
print(arr.var())
```

二维时可以按轴计算：

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr.sum(axis=0))   # 按列求和
print(arr.sum(axis=1))   # 按行求和
```

理解：

- `axis=0`：沿着行方向压缩，得到每列结果
- `axis=1`：沿着列方向压缩，得到每行结果

## 12. 数组形状变换

### `reshape`

```python
arr = np.arange(12)
arr2 = arr.reshape(3, 4)
print(arr2)
```

### 拉平成一维

```python
print(arr2.ravel())
print(arr2.flatten())
```

### 转置

```python
print(arr2.T)
```

最常用的是：

- `reshape()`
- `ravel()`
- `T`

## 13. 拼接与拆分

### 拼接

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate([a, b]))
```

二维拼接：

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(np.vstack([a, b]))   # 垂直拼接
print(np.hstack([a, b]))   # 水平拼接
```

### 拆分

```python
arr = np.array([1, 2, 3, 4, 5, 6])
print(np.split(arr, 3))
```

## 14. 排序与去重

```python
arr = np.array([3, 1, 2, 2, 5])

print(np.sort(arr))
print(np.unique(arr))
```

如果你只想得到排序后的索引：

```python
print(np.argsort(arr))
```

## 15. 数学函数

```python
arr = np.array([1, 4, 9])

print(np.sqrt(arr))
print(np.exp(arr))
print(np.log(arr))
print(np.sin(arr))
print(np.abs(arr))
```

这些都是逐元素处理。

## 16. 随机数

NumPy 的随机模块很常用。

```python
np.random.rand(3)          # 0~1 随机数
np.random.randn(3)         # 标准正态分布
np.random.randint(1, 10, 5)
```

二维随机数组：

```python
np.random.rand(2, 3)
```

设置随机种子：

```python
np.random.seed(42)
```

这样每次结果都一样，方便复现。

## 17. 矩阵乘法

逐元素乘法和矩阵乘法不要混淆。

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(a * b)      # 逐元素乘法
print(a @ b)      # 矩阵乘法
print(np.dot(a, b))
```

初学时重点记住：

- `*` 是逐元素
- `@` 是矩阵乘法

## 18. 常用逻辑函数

```python
arr = np.array([1, 2, 3, 4, 5])

print(np.any(arr > 4))
print(np.all(arr > 0))
print(np.where(arr > 3, 100, 0))
```

`np.where()` 非常常用，相当于批量条件判断。

## 19. 缺失值与特殊值

NumPy 中常见特殊值：

- `np.nan`
- `np.inf`

```python
arr = np.array([1, 2, np.nan, 4])

print(np.isnan(arr))
print(np.nanmean(arr))
```

普通 `mean()` 遇到 `nan` 可能会受影响，所以很多时候用：

- `np.nanmean()`
- `np.nansum()`
- `np.nanmax()`

## 20. 拿到一个数组后的标准观察流程

你以后拿到 NumPy 数组，建议先做这些：

```python
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
print(arr[:5])
```

如果是二维数组：

```python
print(arr[:5, :5])
```

先看结构，再做计算。

## 21. NumPy 和 Pandas 的关系

简单理解：

- NumPy 更底层，主要处理数组
- Pandas 更上层，主要处理表格数据

很多 Pandas 的数值列，底层都是基于 NumPy。

如果你已经在学 Pandas，那么 NumPy 至少要熟悉这些：

- 创建数组
- 索引切片
- 数组运算
- 统计函数
- 形状变换
- 广播

## 22. 最值得先练熟的内容

你不需要一开始就学太多，先练熟下面这些：

1. `np.array()`
2. `np.arange()`、`np.linspace()`
3. `shape`、`ndim`、`dtype`
4. 索引和切片
5. 数组四则运算
6. 广播
7. `sum()`、`mean()`、`max()`、`min()`
8. `reshape()`
9. 条件筛选
10. `np.where()`

## 23. 一段综合示例

```python
import numpy as np

scores = np.array([
    [80, 90, 85],
    [70, 88, 92],
    [95, 85, 91]
])

print("形状:", scores.shape)
print("每个学生总分:", scores.sum(axis=1))
print("每门课平均分:", scores.mean(axis=0))

bonus_scores = scores + 5
print("加分后:")
print(bonus_scores)

print("大于 90 的分数:")
print(scores[scores > 90])
```

这段代码已经涵盖了：

- 二维数组
- 按轴统计
- 广播
- 条件筛选

## 24. 初学者最容易犯的错误

- 把 Python 列表和 NumPy 数组混为一谈
- 不理解 `axis=0` 和 `axis=1`
- 不清楚 `*` 和 `@` 的区别
- 不理解广播机制
- 形状不匹配却强行运算
- 以为切片一定会复制数据

## 25. 学完后该做什么

如果你想真正上手，建议立刻练这几类题：

- 创建各种数组
- 做切片和筛选
- 对二维数组做行列统计
- 做 `reshape` 和拼接
- 用 `np.where()` 做批量条件判断
- 做一个简单成绩分析或销售数据分析

## 26. 一句话总结

NumPy 最重要的本质其实只有一句话：

把“对单个数字做的计算”扩展成“对整个数组一次性做计算”。

只要你真正掌握了数组、广播、统计函数和形状变换，NumPy 就已经入门了。
