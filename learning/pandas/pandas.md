# Pandas 快速学习

这份文档的目标不是让你记住所有 API，而是让你尽快掌握 Pandas 处理中小型表格数据时最核心、最高频、最实用的能力。

如果你能熟练掌握这份文档中的内容，你已经可以胜任大多数常见的数据清洗、分析、汇总和报表处理工作。

## 1. Pandas 是什么

Pandas 是 Python 中最常用的数据分析库，核心用途是：

- 读取表格数据
- 清洗脏数据
- 选择、过滤、排序
- 聚合统计
- 合并多张表
- 处理时间数据
- 导出结果

最常见的使用场景：

- 处理 Excel、CSV
- 做数据分析
- 清洗业务数据
- 生成统计报表

## 2. 先理解两个核心对象

### `Series`

一维数据，类似“带索引的列”。

```python
import pandas as pd

s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s)
```

### `DataFrame`

二维表格，是 Pandas 最重要的对象。

```python
import pandas as pd

df = pd.DataFrame({
    "name": ["Alice", "Bob", "Cindy"],
    "age": [20, 22, 21],
    "score": [90, 85, 95]
})

print(df)
```

你后面绝大多数操作，都是围绕 `DataFrame` 展开。

## 3. 最常用的导入方式

```python
import pandas as pd
```

这是标准写法，必须熟悉。

## 4. 读取数据

### 读取 CSV

```python
df = pd.read_csv("data.csv")
```

### 读取 Excel

```python
df = pd.read_excel("data.xlsx")
```

### 常见参数

```python
df = pd.read_csv("data.csv", encoding="utf-8")
df = pd.read_csv("data.csv", sep=",")
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")
```

你最应该先学会的是：

- `read_csv()`
- `read_excel()`

## 5. 查看数据的第一套动作

拿到数据后，第一件事不是修改，而是先观察。

```python
print(df.head())       # 前 5 行
print(df.tail())       # 后 5 行
print(df.shape)        # 行数、列数
print(df.columns)      # 列名
print(df.dtypes)       # 每列类型
print(df.info())       # 综合信息
print(df.describe())   # 数值列统计信息
```

这是处理数据最重要的习惯之一。

## 6. 选择列和行

### 选择列

```python
df["name"]
df[["name", "score"]]
```

### 用 `loc` 按标签选择

```python
df.loc[0]
df.loc[0, "name"]
df.loc[0:2, ["name", "score"]]
```

### 用 `iloc` 按位置选择

```python
df.iloc[0]
df.iloc[0, 1]
df.iloc[0:3, 0:2]
```

牢记：

- `loc` 看标签
- `iloc` 看位置

## 7. 过滤数据

这是 Pandas 最常用能力之一。

```python
df[df["age"] > 20]
```

```python
df[(df["age"] > 20) & (df["score"] >= 90)]
```

```python
df[df["name"] == "Alice"]
```

### 常见筛选方法

```python
df[df["city"].isin(["Beijing", "Shanghai"])]
df[df["name"].str.contains("A", na=False)]
df[df["score"].between(80, 90)]
df[df["age"].notna()]
```

注意：

- 条件组合用 `&` 和 `|`
- 每个条件要加括号
- 不能用 Python 的 `and` 和 `or`

## 8. 新增列与修改列

```python
df["passed"] = df["score"] >= 60
```

```python
df["double_score"] = df["score"] * 2
```

```python
df["score_level"] = df["score"].apply(
    lambda x: "high" if x >= 90 else "normal"
)
```

### 更推荐的写法

能用向量化运算时，尽量不要先用 `apply()`。

```python
df["bonus"] = df["score"] + 5
```

因为 Pandas 的列运算通常比逐行处理更快。

## 9. 重命名、删除、调整列

### 重命名列

```python
df = df.rename(columns={"name": "student_name", "score": "exam_score"})
```

### 删除列

```python
df = df.drop(columns=["age"])
```

### 删除行

```python
df = df.drop(index=[0, 2])
```

## 10. 排序

```python
df = df.sort_values("score")
```

```python
df = df.sort_values("score", ascending=False 降序
```

```python
df = df.sort_values(["city", "score"], ascending=[True, False])
```

## 11. 缺失值处理

处理数据时，这一部分非常重要。

### 查看缺失值

```python
print(df.isna())
print(df.isna().sum())
```

### 删除缺失值

```python
df = df.dropna()
df = df.dropna(subset=["age"])

df.dropna(
    axis=0,        # 删行 还是 删列
    how='any',     # 只要有缺失就删 / 全部缺失才删
    thresh=None,   # 保留至少多少个非空值
    subset=None,    # 只看哪些列的缺失值
    inplace=False   # 是否直接修改原表
)
```

### 填充缺失值

```python
df["age"] = df["age"].fillna(0)
df["city"] = df["city"].fillna("Unknown")
```

### 用统计值填充

```python
df["score"] = df["score"].fillna(df["score"].mean())
```

高频思路：

- 先看缺失分布
- 再决定删还是填
- 数值列常用均值、中位数
- 类别列常用 `"Unknown"` 或众数

## 12. 重复值处理

```python
df.duplicated() # 遍历每一行，判断「这一行是否在前面出现过」：
df.duplicated().sum() 
```

```python
df = df.drop_duplicates() #删除「完全重复」的行，保留首次出现的行
```

```python
df = df.drop_duplicates(subset=["name"], keep="first") #按指定列（name）去重，保留首次出现的行 
可选 keep="last"：保留最后一次出现的行；keep=False：删除所有重复行（只保留完全唯一的行）
```

## 13. 数据类型转换

```python
df["age"] = df["age"].astype(int) #字符串（object）转为数字(int)
如果列中存在非数字、空值（NaN），会直接报错！
```

```python
df["score"] = pd.to_numeric(df["score"], errors="coerce") 

errors="coerce": 遇到无法转换为数字的内容（如 "abc"），自动将其转为 NaN（空值），不会报错
errors="raise"（默认）：遇到非法值直接报错
errors="ignore"：遇到非法值保留原内容，列类型仍为 object

安全将 score 列转换为数值类型，自动处理非法值
```

```python
df["date"] = pd.to_datetime(df["date"], errors="coerce")
```

最常见的是：

- 字符串转数字：`pd.to_numeric()`
- 字符串转日期：`pd.to_datetime()`

`errors="coerce"`` 的意思是转换失败时变成缺失值 `NaN`，这通常很实用。

## 14. 字符串处理。。

Pandas 对字符串列有专门的 `.str` 接口。

```python
df["name"].str.lower()
df["name"].str.upper()
df["name"].str.strip() 去除字符串首尾的空白字符（空格、制表符、换行符）
df["name"].str.len()
df["email"].str.contains("@", na=False)
df["phone"].str.replace("-", "", regex=False) 替换“-”为空 

如果需要正则替换（如批量替换所有非数字字符），可开启 regex=True：
# 只保留手机号中的数字，去除所有非数字字符
df["phone"].str.replace(r"\D", "", regex=True)

```

这在清洗文本字段时非常常见。

## 15. 数值计算

```python
df["score"].mean() 均值
df["score"].sum()
df["score"].max()
df["score"].min()
df["score"].median() 中位数
df["score"].std() 标准差
```

对整张表：

```python
df[["age", "score"]].mean()
```

## 16. 分组聚合 `groupby`

这是 Pandas 最重要的高级能力之一。

### 按一列分组

```python
df.groupby("city")["score"].mean()
```

### 多种聚合

```python
df.groupby("city")["score"].agg(["count", "mean", "max", "min"])
```

### 多列分组

```python
df.groupby(["city", "gender"])["score"].mean()
```

### 命名聚合

```python
result = df.groupby("city").agg(
    avg_score=("score", "mean"),
    max_score=("score", "max"),
    student_count=("name", "count")
)
("目标列名", "聚合函数")
```

这个语法非常值得熟悉。

## 17. 分组后还原成普通表

很多分组结果会把分组列变成索引，通常需要恢复：

```python
result = df.groupby("city")["score"].mean().reset_index()
```

这是非常高频的操作。

## 18. 排名、累计、窗口类常用操作

```python
df["rank"] = df["score"].rank(ascending=False)
df["cum_sum"] = df["score"].cumsum()
df["cum_max"] = df["score"].cummax()
```

分组内排名：

```python
df["city_rank"] = df.groupby("city")["score"].rank(ascending=False)
```

## 19. 排序后取每组 Top N

这是业务里很常见的问题。

```python
top1 = (
    df.sort_values(["city", "score"], ascending=[True, False])
      .groupby("city")
      .head(1)
)
```

## 20. 合并数据 `merge`

这也是最核心的能力之一，必须熟练。

假设有两张表：

```python
students = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["Alice", "Bob", "Cindy"]
})

scores = pd.DataFrame({
    "id": [1, 2, 3],
    "score": [90, 85, 95]
})
```

### 内连接

```python
df = pd.merge(students, scores, on="id", how="inner")
```

### 左连接

```python
df = pd.merge(students, scores, on="id", how="left")
```

### 常见连接方式

- `inner`：两边都有才保留
- `left`：保留左表全部
- `right`：保留右表全部
- `outer`：两边全部保留

这是你处理多张表时必须掌握的内容。

## 21. 纵向拼接 `concat`

```python
df = pd.concat([df1, df2], axis=0)。上下拼接
```

横向拼接：

```python
df = pd.concat([df1, df2], axis=1) 左右拼接
```

理解区别：

- `merge` 是按键关联
- `concat` 是按方向拼接

## 22. 透视表 `pivot_table`

做汇总报表时非常强。

```python
table = pd.pivot_table(
    df,
    index="city",
    columns="gender",
    values="score",
    aggfunc="mean"
)
```

这可以快速形成“按行列交叉统计”的报表。

## 23. 时间数据处理

Pandas 对时间列支持很强，必须掌握基础。

### 转换为日期

```python
df["date"] = pd.to_datetime(df["date"])
```

### 提取年、月、日

```python
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["weekday"] = df["date"].dt.day_name()
```

### 按月份汇总

```python
df.groupby(df["date"].dt.to_period("M"))["sales"].sum()
```

### 日期筛选

```python
df[df["date"] >= "2024-01-01"]
```

## 24. 索引的基本理解

Pandas 每行都有索引，默认是 `0, 1, 2...`。

```python
df.index
df = df.set_index("id")
df = df.reset_index()
```

初学阶段只需要知道：

- 索引会影响选择和对齐
- 很多计算会按索引自动对齐
- 用完特殊索引后，常常要 `reset_index()`

## 25. `apply()`、`map()`、`applymap()` 怎么理解

### `map()`

常用于单列映射。

```python
df["gender_cn"] = df["gender"].map({"M": "男", "F": "女"})
```

### `apply()`

常用于列或行级处理。

```python
df["score_level"] = df["score"].apply(lambda x: "A" if x >= 90 else "B")
```

按行处理：

```python
df["desc"] = df.apply(
    lambda row: f"{row['name']}-{row['score']}",
    axis=1
)
```

记住：

- 能直接列运算就别先用 `apply`
- `axis=1` 按行处理，通常更慢

## 26. 导出数据

### 导出 CSV

```python
df.to_csv("output.csv", index=False, encoding="utf-8-sig")
```

### 导出 Excel

```python
df.to_excel("output.xlsx", index=False)
```

`index=False` 很常用，否则索引会被额外导出。

## 27. 处理真实数据的标准流程

你以后处理数据，建议固定按这个顺序：

1. 读取数据
2. 观察数据结构
3. 检查缺失值、重复值、类型问题
4. 清洗列名和字段格式
5. 过滤无效数据
6. 做特征列或派生列
7. 分组统计或合并表
8. 导出结果

这比死记 API 更重要。

## 28. 一段完整示例

```python
import pandas as pd

df = pd.read_csv("sales.csv")

# 查看数据
print(df.head())
print(df.info())

# 清洗
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["city"] = df["city"].str.strip()

df = df.dropna(subset=["order_date", "amount"])
df = df.drop_duplicates()

# 过滤
df = df[df["amount"] > 0]

# 新增列
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# 汇总
result = df.groupby(["month", "city"]).agg(
    total_amount=("amount", "sum"),
    order_count=("amount", "count"),
    avg_amount=("amount", "mean")
).reset_index()

# 排序
result = result.sort_values(["month", "total_amount"], ascending=[True, False])

# 导出
result.to_csv("sales_summary.csv", index=False, encoding="utf-8-sig")
```

这段代码已经覆盖了 Pandas 处理业务数据的大部分常见动作。

## 29. 你必须熟练的高频 API 清单

下面这些需要达到“看到问题就知道该用哪个”的水平：

- `pd.read_csv()`
- `pd.read_excel()`
- `df.head()`
- `df.info()`
- `df.describe()`
- `df["col"]`
- `df.loc[]`
- `df.iloc[]`
- 条件过滤
- `sort_values()`
- `rename()`
- `drop()`
- `fillna()`
- `dropna()`
- `drop_duplicates()`
- `astype()`
- `pd.to_numeric()`
- `pd.to_datetime()`
- `.str`
- `.dt`
- `groupby()`
- `agg()`
- `reset_index()`
- `merge()`
- `concat()`
- `pivot_table()`
- `to_csv()`
- `to_excel()`

## 30. 最容易犯的错误

### 1. 忘了赋值回去

很多 Pandas 方法不会修改原表。

```python
df = df.dropna()
```

而不是：

```python
df.dropna()
```

### 2. 链式赋值问题

像下面这种写法容易出问题：

```python
df[df["score"] > 60]["passed"] = True
```

更安全的写法：

```python
df.loc[df["score"] > 60, "passed"] = True
```

### 3. 把 `and`、`or` 用到 Pandas 条件里

错误：

```python
df[(df["age"] > 20) and (df["score"] > 80)]
```

正确：

```python
df[(df["age"] > 20) & (df["score"] > 80)]
```

### 4. 忘记处理缺失值

很多聚合和转换错误，本质上都是 `NaN` 导致的。

### 5. 日期列没转成 datetime

如果日期还是字符串，你很多 `.dt` 操作都用不了。

## 31. 提升到熟练运用的训练方法

如果你真想熟练，不要只是看文档，直接反复练这 5 类任务：

1. 清洗一份脏 CSV
2. 按多个维度做汇总统计
3. 合并两到三张表
4. 做月度销售分析
5. 导出整洁结果表

只要你能连续独立做完这 5 类任务，Pandas 基本就进入熟练区了。

## 32. 建议你背下来的分析模板

```python
import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())
print(df.info())
print(df.isna().sum())

df = df.drop_duplicates()

# 根据实际情况做转换
# df["date"] = pd.to_datetime(df["date"], errors="coerce")
# df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# 根据实际情况做过滤
# df = df[df["amount"] > 0]

result = df.groupby("category").agg(
    count=("category", "count")
).reset_index()

print(result)
```

这是一个非常好的通用起手模板。

## 33. 一句话总结

如果只保留最重要的 Pandas 能力，其实就是这 6 个：

- 读取数据
- 选取和过滤
- 清洗缺失值和重复值
- 类型转换
- 分组聚合
- 合并与导出

把这 6 个练熟，你就已经能高效处理绝大多数表格数据。
