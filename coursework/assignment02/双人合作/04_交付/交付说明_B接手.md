# 交付说明 — 给 B 组员的接手文档（Part A → Part B 交接）

> 交接人：A（mc65236）｜日期：2026-10-21
> 你的部分：Folium 地图 + Plotly/Dash 仪表盘
> 数据文件：**`arabica_clean_partA.csv`**（本目录，594.5 KB，1310 行 × 44 列）

---

## 1. 数据文件怎么用

```python
import pandas as pd
df = pd.read_csv('arabica_clean_partA.csv')   # 1310 行 × 44 列
```

这是 **Arabica 清洗后数据**（Robusta 已剔除——评分尺度不同，不要合并）。所有字段都是清洗后的，可直接用于你的地图和仪表盘。

## 2. 清洗口径（你要写进提案/报告的部分）

| 处理 | 内容 |
|---|---|
| 无效记录 | 剔除 Total.Cup.Points = 0 的 1 条（1311 → 1310） |
| 海拔 | 原始列 `Altitude` 是脏文本；**用数值列 `altitude_mean_meters`**（米）。修正了 14 条异常（英尺误标换算、解析错误如 11000→1100m）；<100m 置缺失。缺失 245 条，用前请 `dropna(subset=['altitude_mean_meters'])` |
| 国家名 | 34 个国家已标准化：`Tanzania, United Republic Of`→`Tanzania`；`United States (Hawaii)`/`(Puerto Rico)`→`United States`；`Cote d?Ivoire`→`Cote d'Ivoire` |
| 处理法 | 6 类：Washed / Wet、Natural / Dry、Semi-washed / Semi-pulped、Pulped natural / honey、Other、Unknown（原缺失 152 → Unknown） |
| 品种/地区 | 缺失 → Unknown |
| 感官评分 | Aroma/Flavor/Aftertaste/Acidity/Body/Balance 等 **0 缺失**，直接用 |

## 3. 重点字段（你的部分会用到的）

| 字段 | 说明 | 你的用途 |
|---|---|---|
| `Country.of.Origin` | 34 国（标准化后） | Folium 地图的国家维度 |
| `Total.Cup.Points` | 总分（100 分制，均值 82.1） | 地图气泡大小 / 仪表盘主指标 |
| `altitude_mean_meters` | 海拔（米，含缺失） | 仪表盘海拔筛选器 |
| `Aroma` | 香气分 | 仪表盘香气筛选器 |
| `Flavor` / `Acidity` / `Body` | 风味/酸度/醇厚度 | 多维对比 |
| `Processing.Method` | 6 类 | 仪表盘筛选器 / 分组 |
| `Variety` | 品种（Caturra/Bourbon/Typica…） | 可选维度 |

## 4. 两个 B 必须注意的点

1. **经纬度问题**：数据**没有经纬度列**。做 Folium 地图需要把 34 个国家名映射到坐标（用字典或 geopy/nominatim）。国家名已标准化，映射很简单。
2. **缺失处理**：海拔 245 条缺失。做海拔相关图表/筛选时先 `dropna`；做地图气泡时不依赖海拔（用国家维度即可）。

## 5. 可参考的 A 部分代码风格

我的 notebook 在上级 `02_代码/`：
- `...PartA-Step3-mc65236.ipynb`（EDA，5 图）
- `...PartA-Step4-mc65236.ipynb`（静态图 6 张，含小提琴/箱形）

建议你的仪表盘至少包含：**产地下拉 + 香气分数范围 + 海拔范围** 三个筛选器（对应选题原文"產國、香氣分數、海拔高度"动态筛选），输出按 Total.Cup.Points 排名。

## 6. 文件位置速览

```
双人合作/
├── 01_数据/arabica_data_cleaned.csv         原始数据（A 用，你可留档）
├── 02_代码/                                  A 的 4 个 notebook + 生成脚本
├── 03_截图/Step3_*.png, Step4_*.png           A 的图（提案可复用）
├── 04_交付/
│   ├── arabica_clean_partA.csv     ← ★ 你的数据（用这个）
│   └── 交付说明.md                  ← 本文件
└── 05_提案文档/                              提案（两人共同，未写）
```

有问题随时找 A（mc65236）。加油！
