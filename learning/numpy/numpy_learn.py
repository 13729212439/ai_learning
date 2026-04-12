import numpy as np

# 简单销售数据：3 个产品在 4 个月中的销量
products = np.array(["手机", "耳机", "键盘"])
months = np.array(["1月", "2月", "3月", "4月"])

sales_qty = np.array([
    [120, 135, 150, 160],  # 手机
    [220, 210, 240, 230],  # 耳机
    [95, 110, 105, 120]    # 键盘
])

# 每个产品单价
unit_price = np.array([3999, 299, 159])

# 销售额 = 销量 * 单价
sales_amount = sales_qty * unit_price.reshape(3,1) 

print("销量数据：")
print(sales_qty)

print("\n每个产品总销量：")
print({str(product): int(total) for product, total in zip(products, sales_qty.sum(axis=1))})
print(*(f"{product}:{int(total)}" for product, total in zip(products, sales_qty.sum(axis=1))))

print("\n每个月总销量：")
print({str(month): int(total) for month, total in zip(months, sales_qty.sum(axis=0))})

print("\n每个产品总销售额：")
print({str(product): int(total) for product, total in zip(products, sales_amount.sum(axis=1))})

best_product_index = np.argmax(sales_qty.sum(axis=1)) # 找到销量最高的产品索引
print("\n销量最高的产品：", products[best_product_index])

print("\n销量大于 200 的数据：")
print(np.where(sales_qty > 200, sales_qty, 0))
