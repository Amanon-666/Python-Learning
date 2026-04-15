import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 加载数据集
tips = sns.load_dataset(name="tips", cache=True, data_home="./seaborn-data")
print(tips.head())

# 添加一列，小费占总消费的百分比
tips['tip_pct'] = 100 * tips['tip'] / tips['total_bill']

# 使用函数 FacetGrid 绘图
grid = sns.FacetGrid(tips, row="sex", col="time", margin_titles=True)
grid.map(plt.hist, "tip_pct", bins=np.linspace(0, 40, 15))

plt.show()