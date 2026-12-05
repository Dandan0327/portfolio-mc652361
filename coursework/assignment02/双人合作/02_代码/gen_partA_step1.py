# -*- coding: utf-8 -*-
"""生成 Part A 第一步 notebook：数据获取与初探"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

md("# Assignment 02 双人项目 — Part A（数据清洗 + EDA + 静态图）\n"
   "## Step 1：数据获取与初步探查\n\n"
   "**Student ID: mc65236**\n\n"
   "- 数据源：Coffee Quality Institute (CQI) 杯测数据（Kaggle volpatto 版 / GitHub jldbc 仓库）\n"
   "- 文件：`01_数据/arabica_data_cleaned.csv`、`01_数据/robusta_data_cleaned.csv`\n"
   "- 本步目标：确认数据结构、字段、样本量、关键变量分布与脏数据情况")

code("import pandas as pd\nimport numpy as np\n\n"
     "ARABICA_PATH = r'F:\\澳大作业\\7204\\Assignment02\\双人合作\\01_数据\\arabica_data_cleaned.csv'\n"
     "ROBUSTA_PATH = r'F:\\澳大作业\\7204\\Assignment02\\双人合作\\01_数据\\robusta_data_cleaned.csv'\n\n"
     "arabica = pd.read_csv(ARABICA_PATH)\nrobusta = pd.read_csv(ROBUSTA_PATH)\n"
     "print('Arabica shape:', arabica.shape)\nprint('Robusta shape:', robusta.shape)")

code("print('列名列表：')\nfor i, c in enumerate(arabica.columns):\n    print(f'{i:2d}. {c}')")

md("### 目标变量：Total.Cup.Points（总分，100 分制）")

code("print(arabica['Total.Cup.Points'].describe())\n"
     "print('\\n分数为 0 的记录数（无效评分）：', (arabica['Total.Cup.Points'] == 0).sum())")

md("### 产地分布（Country.of.Origin）")

code("country_counts = arabica['Country.of.Origin'].value_counts()\n"
     "print('国家数量：', len(country_counts))\nprint(country_counts.head(15))")

md("### 加工处理法分布（Processing.Method）")

code("print(arabica['Processing.Method'].value_counts())")

md("### 海拔字段探查（Altitude —— 预期为脏数据）")

code("# 原始海拔文本的样本\nprint('原始 Altitude 前 15 条：')\nprint(arabica['Altitude'].head(15).tolist())")

code("# 数据集中已有解析好的海拔数值列\nprint('altitude_low_meters / high / mean 缺失数：')\n"
     "for c in ['altitude_low_meters', 'altitude_high_meters', 'altitude_mean_meters']:\n"
     "    print(f'  {c}: {arabica[c].isnull().sum()} missing')\n\n"
     "# 检查海拔数值列是否有异常值（咖啡种植一般不超过 2500m）\n"
     "alt = arabica['altitude_mean_meters'].dropna()\n"
     "print('\\naltitude_mean_meters 统计：')\nprint(alt.describe())\n"
     "print('\\n> 3000m 的记录数：', (alt > 3000).sum())\nprint('< 100m 的记录数：', (alt < 100).sum())")

md("### 缺失值总览")

code("missing = arabica.isnull().sum().sort_values(ascending=False)\n"
     "print(missing[missing > 0].head(20))")

md("### 初步结论\n\n"
   "1. Arabica 数据 **1311 行 × 44 列**，Robusta 28 行（评分尺度不同，后续只用 Arabica）。\n"
   "2. 总分均值 82.12，范围 0–90.58；存在 **1 条 0 分无效记录**（需剔除）。\n"
   "3. 产地覆盖广（36+ 国家）：墨西哥、哥伦比亚、危地马拉、巴西为主。\n"
   "4. 处理法：Washed/Wet 812、Natural/Dry 251、Semi-washed 56、Other 26、Pulped natural/honey 14。\n"
   "5. 海拔原始文本为脏数据（范围/单位/文字混杂），但已有解析列 `altitude_mean_meters` 等，缺失 227 条，需进一步检查异常值（>3000m 疑似英尺误标）。\n"
   "6. 缺失较多：Lot.Number(1041)、Farm.Name(356)、Variety(201)、Processing.Method(152) 等。")

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
out = r'F:\澳大作业\7204\Assignment02\双人合作\02_代码\CISC7204-Assgn02-PairProject-PartA-Step1-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
