from pathlib import Path

import pandas as pd
# import numpy as np
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "learning" / "data" / "police.csv"


def section(title: str) -> None:
    print(f"\n{'=' * 20} {title} {'=' * 20}")


def load_data() -> pd.DataFrame:
    """读取原始数据。"""
    return pd.read_csv(DATA_PATH)


def inspect_data(df: pd.DataFrame) -> None:
    """拿到数据后的第一步：先观察，不急着改。"""
    section("1. 初步查看数据")
    print("数据路径:", DATA_PATH)
    print("形状:", df.shape)
    print("\n前 5 行:")
    print(df.head())
    print("\n列名:")
    print(df.columns.tolist())
    print("\n数据类型和非空值概况:")
    print(df.info())
    print("\n缺失值数量:")
    print(df.isna().sum().sort_values(ascending=False))
    print("\n数值列统计:")
    print(df.describe())


def inspect_categorical_columns(df: pd.DataFrame) -> None:
    """快速查看类别型字段，理解数据分布。"""
    section("2. 类别字段分布")
    categorical_columns = [
        "driver_gender",
        "driver_race",
        "violation",
        "stop_outcome",
        "stop_duration",
        "search_conducted",
        "is_arrested",
        "drugs_related_stop",
    ]

    for col in categorical_columns:
        print(f"\n[{col}] value_counts(dropna=False):")
        print(df[col].value_counts(dropna=False).head(10))


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    清洗思路：
    1. 复制原表，避免污染原始 df
    2. 合并日期时间列
    3. 删除缺失过多且当前学习价值较低的列
    4. 统一布尔列和字符串列
    """
    section("3. 数据清洗")

    clean_df = df.copy()
    #时间列合并成一个 datetime 列，方便后续分析
    clean_df["stop_datetime"] = pd.to_datetime(
        clean_df["stop_date"] + " " + clean_df["stop_time"],
        errors="coerce",
    )
    #删除缺失过多且当前学习价值较低的列
    clean_df = clean_df.drop(columns=["stop_date", "stop_time", "county_name", "search_type"])
    #填充字符串列的缺失值为 "Unknown"，布尔列的缺失值为 False
    clean_df["driver_gender"] = clean_df["driver_gender"].fillna("Unknown")
    clean_df["driver_race"] = clean_df["driver_race"].fillna("Unknown")
    clean_df["violation"] = clean_df["violation"].fillna("Unknown")
    clean_df["stop_outcome"] = clean_df["stop_outcome"].fillna("Unknown")
    clean_df["stop_duration"] = clean_df["stop_duration"].fillna("Unknown")
    #布尔列填充 False，并转换为 bool 类型
    bool_columns = ["search_conducted", "is_arrested", "drugs_related_stop"]
    for col in bool_columns:
        clean_df[col] = clean_df[col].fillna(False).astype(bool)
    #将年龄列转换为数值类型，无法转换的填充为 NaN
    clean_df["driver_age"] = pd.to_numeric(clean_df["driver_age"], errors="coerce")
    clean_df["driver_age_raw"] = pd.to_numeric(clean_df["driver_age_raw"], errors="coerce")
    #从 stop_datetime 中提取年、月、小时等时间特征
    clean_df["year"] = clean_df["stop_datetime"].dt.year
    clean_df["month"] = clean_df["stop_datetime"].dt.month
    clean_df["hour"] = clean_df["stop_datetime"].dt.hour
    #重新排列列顺序，把 stop_datetime 放在最前面
    ordered_columns = ["stop_datetime"] + [col for col in clean_df.columns if col != "stop_datetime"]
    clean_df = clean_df[ordered_columns]

    print("清洗后形状:", clean_df.shape)
    print("\n清洗后缺失值数量:")
    print(clean_df.isna().sum().sort_values(ascending=False))
    print("\n清洗后前 5 行:")
    print(clean_df.head())

    return clean_df


def analyze_missing_and_duplicates(df: pd.DataFrame) -> None:
    """缺失值和重复值是接手新数据集时必须先排查的内容。"""
    section("4. 缺失值与重复值")
    print("缺失值数量:")
    print(df.isna().sum().sort_values(ascending=False))
    print("\n重复行数量:", df.duplicated().sum())
    print("重复的stop_datetime 数量:", df["stop_datetime"].duplicated().sum())


def filter_examples(df: pd.DataFrame) -> None:
    """展示条件筛选的典型写法。"""
    section("5. 条件筛选示例")

    arrested_df = df[df["is_arrested"]] #筛选列为 True 的行
    young_speeding_df = df[(df["driver_age"] < 25) & (df["violation"] == "Speeding")]
    night_stop_df = df[df["hour"].between(0, 5)]

    print("被逮捕记录数:", len(arrested_df))
    print("25 岁以下且因 Speeding 被拦下的记录数:", len(young_speeding_df))
    print("凌晨 0-5 点的拦截记录数:", len(night_stop_df))

    print("\n25 岁以下且 Speeding 的前 5 行:")
    print(young_speeding_df[["stop_datetime", "driver_gender", "driver_age", "violation"]].head())


def feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    """演示拿到数据后如何构造新列。"""
    section("6. 特征工程")

    featured_df = df.copy()

    #cut根据年龄划分年龄段，bins 定义边界，labels 定义标签，include_lowest=True 包含左边界
    featured_df["age_group"] = pd.cut( 
        featured_df["driver_age"],
        bins=[0, 18, 25, 40, 60, 100],
        labels=["<=18", "19-25", "26-40", "41-60", "60+"],
        include_lowest=True,
    )
    #从 stop_datetime 中提取小时，并判断是否为夜间拦截（0-5 点）
    featured_df["is_night_stop"] = featured_df["hour"].between(0, 5)
    #从 stop_datetime 中提取年月，格式为 "YYYY-MM",to_period("M") 可以直接转换为年月周期，astype(str) 转回字符串格式
    featured_df["year_month"] = featured_df["stop_datetime"].dt.to_period("M").astype(str)

    print("新增列后的前 5 行:")
    print(featured_df[["stop_datetime", "driver_age", "age_group", "hour", "is_night_stop", "year_month"]].head())

    return featured_df


def groupby_analysis(df: pd.DataFrame) -> None:
    """groupby 是 Pandas 最值得重点练习的能力。"""
    section("7. 分组聚合分析")

    violation_summary = (
        df.groupby("violation")
        .agg(
            stop_count=("violation", "count"), #count 统计每类违法的记录数
            arrest_count=("is_arrested", "sum"),  #Boolean 列求和相当于计数 True 的数量
            search_count=("search_conducted", "sum"), #同上，统计进行搜查的记录数
            avg_driver_age=("driver_age", "mean"), #数值列求平均年龄，了解不同违法类型的年龄分布
        )
        .sort_values("stop_count", ascending=False)
    ) # 为什么用()包裹整个链式调用？因为它让代码更清晰，避免了中间变量的命名，同时也更容易调整分析步骤的顺序和内容。
    #可以不用()，但会需要在每一步都赋值给一个新变量，代码会更冗长。
    print("按违法类型汇总:")
    print(violation_summary.head(10))

    arrest_rate_by_gender = (
        df.groupby("driver_gender")
        .agg(
            total_stops=("driver_gender", "count"),
            arrest_rate=("is_arrested", "mean"), #逮捕率是 is_arrested 列的平均值，因为它是布尔类型，平均值就是 True 的比例
            search_rate=("search_conducted", "mean"),#搜查率同理，是 search_conducted 列的平均值
        )
        .sort_values("total_stops", ascending=False)
    )
    print("\n按性别统计拦截、逮捕和搜查比例:")
    print(arrest_rate_by_gender)

    age_group_summary = (
        df.groupby("age_group")
        .agg(
            total_stops=("age_group", "count"),
            arrest_rate=("is_arrested", "mean"),
            drug_related_rate=("drugs_related_stop", "mean"),
        )
    )
    print("\n按年龄段统计:")
    print(age_group_summary)


def pivot_and_time_analysis(df: pd.DataFrame) -> None:
    """演示时间维度和透视表分析。"""
    section("8. 时间与透视分析")

    monthly_stop_count = (
        df.groupby("year_month")
        .size() #size 统计每个月的记录数，相当于 count，但更简洁
        .rename("stop_count")
        .reset_index()
    )
    print("按月统计拦截次数:")
    print(monthly_stop_count.head(12))

    # pivot_table 可以同时指定行索引、列索引和聚合函数，而 groupby 需要先分组再聚合，通常只能指定一个层级的分组。
    hourly_pivot = pd.pivot_table( #pivot_table 是另一种常用的分组聚合方法，适合做多维度的交叉分析
        df,
        index="hour", 
        columns="driver_gender", #以小时为行索引，性别为列索引
        values="is_arrested", #以 is_arrested 列的平均值作为聚合结果，得到每小时每个性别的逮捕率
        aggfunc="mean",
    )
    print("\n按小时和性别统计逮捕率透视表:")
    print(hourly_pivot.head(12))
    #如果用 groupby 来实现同样的功能，代码会更冗长：
    # hourly_groupby = (
    #     df.groupby(["hour", "driver_gender"])
    #     .agg(arrest_rate=("is_arrested", "mean"))
    #     .unstack(level="driver_gender") #unstack 将分组结果转换为透视表格式
    # )
    # print(hourly_groupby.head(12))



def sorting_and_topn_examples(df: pd.DataFrame) -> None:
    """补充排序和 Top N 的典型套路。"""
    section("9. 排序与 Top N")

    top_violation_months = (
        df.groupby(["year_month", "violation"])
        .size()
        .rename("stop_count")
        .reset_index()
        .sort_values(["year_month", "stop_count"], ascending=[True, False])
        .groupby("year_month") 
        #为什么要在排序后再 groupby？因为我们想要每个月的 Top 3 违法类型，
        # 所以需要先按月和违法类型统计数量并排序，然后再按月分组取前3。
        .head(3)
    )

    print("每个月最常见的 3 类违法行为:")
    print(top_violation_months.head(15))


def learning_notes() -> None:
    """明确告诉你接手新数据集时的推荐流程。"""
    section("10. 拿到数据集后的推荐流程")
    steps = [
        "1. read_csv/read_excel 先读进来，马上看 head、shape、columns、info。",
        "2. 用 isna().sum()、duplicated().sum() 先检查数据质量。",
        "3. 把日期、数字、布尔列转成正确类型。",
        "4. 明确哪些列保留，哪些列删除，哪些列需要填充。",
        "5. 用条件筛选快速定位重点子集。",
        "6. 用新列表达业务含义，比如年龄段、月份、是否夜间。",
        "7. 用 groupby、agg、pivot_table 做核心统计。",
        "8. 最后再考虑导出结果，而不是一开始就改动整张表。",
    ]
    for step in steps:
        print(step)


def main() -> None:
    raw_df = load_data()
    inspect_data(raw_df)
    inspect_categorical_columns(raw_df)

    clean_df = clean_data(raw_df)
    analyze_missing_and_duplicates(clean_df)
    filter_examples(clean_df)

    featured_df = feature_engineering(clean_df)
    groupby_analysis(featured_df)
    pivot_and_time_analysis(featured_df)
    sorting_and_topn_examples(featured_df)
    learning_notes()


if __name__ == "__main__":
    main()
