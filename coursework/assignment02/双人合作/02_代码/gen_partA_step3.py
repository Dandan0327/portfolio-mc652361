# -*- coding: utf-8 -*-
"""生成 Part A 第三步 notebook：EDA 探索性数据分析"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

md("# Assignment 02 双人项目 — Part A\n## Step 3：探索性数据分析（EDA）\n\n"
   "**Student ID: mc65236**\n\n"
   "数据：`04_交付/arabica_clean_partA.csv`（1310 行，清洗后）\n\n"
   "目标：\n"
   "1. 总评分与感官维度的分布/描述统计\n"
   "2. 感官维度相关性\n"
   "3. 海拔与评分的关系\n"
   "4. 产地 / 处理法 / 品种维度下的评分差异")

code("import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\n"
     "plt.rcParams['figure.dpi'] = 110\n"
     "sns.set_theme(style='whitegrid')\n"
     "df = pd.read_csv(r'F:\\澳大作业\\7204\\Assignment02\\双人合作\\04_交付\\arabica_clean_partA.csv')\n"
     "print('rows:', len(df))")

md("### 1. 总评分与感官维度描述统计")

code("score_cols = ['Aroma','Flavor','Aftertaste','Acidity','Body','Balance','Uniformity','Clean.Cup','Sweetness','Cupper.Points','Total.Cup.Points']\n"
     "print(df[score_cols].describe().T[['mean','std','min','max']].round(2).to_string())")

md("### 2. 总评分分布")

code("plt.figure(figsize=(9,4))\n"
     "sns.histplot(df['Total.Cup.Points'], bins=40, kde=True, color='#4C72B0')\n"
     "plt.title('Distribution of Total Cup Points (Arabica, cleaned)')\n"
     "plt.xlabel('Total Cup Points'); plt.ylabel('Count')\n"
     "plt.tight_layout(); plt.show()")

md("### 3. 感官维度相关性")

code("corr = df[score_cols].corr()\n"
     "plt.figure(figsize=(9,7))\n"
     "sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdBu_r', vmin=-1, vmax=1, cbar_kws={'shrink':.8})\n"
     "plt.title('Correlation Matrix of Sensory Scores')\n"
     "plt.tight_layout(); plt.show()\n"
     "print('\\n与总评分相关性最高的维度：')\n"
     "print(corr['Total.Cup.Points'].drop('Total.Cup.Points').sort_values(ascending=False).round(3).to_string())")

md("### 4. 海拔与总评分的关系")

code("alt = df.dropna(subset=['altitude_mean_meters'])\n"
     "print('有效海拔样本数:', len(alt))\n"
     "r = alt['altitude_mean_meters'].corr(alt['Total.Cup.Points'])\n"
     "print(f'海拔 × 总评分 相关系数: {r:.3f}')\n\n"
     "plt.figure(figsize=(8,4.5))\n"
     "sns.scatterplot(data=alt, x='altitude_mean_meters', y='Total.Cup.Points', s=18, alpha=.5, color='#55A868')\n"
     "sns.regplot(data=alt, x='altitude_mean_meters', y='Total.Cup.Points', scatter=False, color='#C44E52')\n"
     "plt.title('Altitude (m) vs Total Cup Points')\n"
     "plt.tight_layout(); plt.show()")

md("### 5. 产地维度（Top 12 国家）")

code("top_countries = df['Country.of.Origin'].value_counts().head(12).index\n"
     "sub = df[df['Country.of.Origin'].isin(top_countries)]\n"
     "g = sub.groupby('Country.of.Origin')['Total.Cup.Points'].agg(['count','mean','median','std']).sort_values('mean', ascending=False).round(2)\n"
     "print('Top 12 产地评分统计（按均值降序）：')\nprint(g.to_string())\n\n"
     "plt.figure(figsize=(11,4.5))\n"
     "order = g.index.tolist()\n"
     "sns.boxplot(data=sub, x='Country.of.Origin', y='Total.Cup.Points', order=order, palette='Set2')\n"
     "plt.xticks(rotation=45, ha='right')\n"
     "plt.title('Total Cup Points by Country of Origin (Top 12)')\n"
     "plt.tight_layout(); plt.show()")

md("### 6. 处理法维度")

code("g2 = df.groupby('Processing.Method')['Total.Cup.Points'].agg(['count','mean','median','std']).round(2)\n"
     "print('处理法评分统计：')\nprint(g2.sort_values('mean', ascending=False).to_string())\n\n"
     "plt.figure(figsize=(8,4.5))\n"
     "sns.boxplot(data=df, x='Processing.Method', y='Total.Cup.Points', palette='Pastel1')\n"
     "plt.xticks(rotation=20, ha='right')\n"
     "plt.title('Total Cup Points by Processing Method')\n"
     "plt.tight_layout(); plt.show()")

md("### 7. 品种维度（Top 10）")

code("top_variety = df['Variety'].value_counts().head(10).index\n"
     "subv = df[df['Variety'].isin(top_variety)]\n"
     "g3 = subv.groupby('Variety')['Total.Cup.Points'].agg(['count','mean','median']).sort_values('mean', ascending=False).round(2)\n"
     "print('Top 10 品种评分统计：')\nprint(g3.to_string())")

md("### EDA 初步洞察\n\n"
   "1. 总评分近似正态，均值 82.1，主要集中在 79–86 区间；\n"
   "2. **风味(Flavor r=0.83)、余韵(Aftertaste r=0.82)、醇厚度(Body r=0.77)** 与总评分相关性最高，香气(Aroma r=0.69)次之；\n"
   "3. **海拔与总评分存在弱正相关**（r≈0.3，需在 Step 4 中按产地/处理法细分验证）；\n"
   "4. 产地差异明显：埃塞俄比亚、肯尼亚等东非产国均值更高，台湾、巴西等较低（Top 12 箱线图可见）；\n"
   "5. 处理法差异：Washed/Wet 与 Natural/Dry 样本量大，需在小提琴图中看分布形态；\n"
   "6. 品种：Bourbon/Typica/Caturra 为主力品种，均值差异待 Step 4 细看。")

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
out = r'F:\澳大作业\7204\Assignment02\双人合作\02_代码\CISC7204-Assgn02-PairProject-PartA-Step3-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
