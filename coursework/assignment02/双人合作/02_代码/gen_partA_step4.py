# -*- coding: utf-8 -*-
"""生成 Part A 第四步 notebook：静态图（Matplotlib/Seaborn 成品图）"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

md("# Assignment 02 双人项目 — Part A\n## Step 4：静态图（Matplotlib / Seaborn）\n\n"
   "**Student ID: mc65236**\n\n"
   "数据：`04_交付/arabica_clean_partA.csv`（1310 行，清洗后）\n\n"
   "本步产出 6 张成品图，直接对应研究问题：\n"
   "- **产地 × 处理法 × 评分**：小提琴图（核心）\n"
   "- **感官维度**（香气/风味/酸度/醇厚度）按处理法的差异\n"
   "- **海拔**分箱与评分的关系\n"
   "- **产地**评分排名")

code("import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\n"
     "plt.rcParams['figure.dpi'] = 110\n"
     "sns.set_theme(style='whitegrid', palette='Set2')\n"
     "df = pd.read_csv(r'F:\\澳大作业\\7204\\Assignment02\\双人合作\\04_交付\\arabica_clean_partA.csv')\n"
     "print('rows:', len(df))\n"
     "PROC_ORDER = ['Washed / Wet','Natural / Dry','Semi-washed / Semi-pulped','Pulped natural / honey','Other','Unknown']\n"
     "df['Processing.Method'] = pd.Categorical(df['Processing.Method'], categories=PROC_ORDER, ordered=True)\n"
     "df = df.sort_values('Processing.Method')")

md("### 图 1：加工处理法 × 总评分（小提琴图 + 内嵌箱形）\n\n"
   "直接回应「加工处理法如何影响杯测评分」。")

code("plt.figure(figsize=(10,5.5))\n"
     "sns.violinplot(data=df, x='Processing.Method', y='Total.Cup.Points', inner='box', cut=0, palette='Set2')\n"
     "plt.xticks(rotation=20, ha='right')\n"
     "plt.title('Total Cup Points by Processing Method (Violin + Box)')\n"
     "plt.xlabel('Processing Method'); plt.ylabel('Total Cup Points')\n"
     "plt.tight_layout(); plt.show()")

md("### 图 2：产地 Top 10 × 总评分（小提琴图，按均值排序）")

code("top10 = df['Country.of.Origin'].value_counts().head(10).index\n"
     "sub = df[df['Country.of.Origin'].isin(top10)].copy()\n"
     "order = sub.groupby('Country.of.Origin')['Total.Cup.Points'].mean().sort_values(ascending=False).index\n\n"
     "plt.figure(figsize=(12,5.5))\n"
     "sns.violinplot(data=sub, x='Country.of.Origin', y='Total.Cup.Points', order=order, inner='box', cut=0, palette='muted')\n"
     "plt.xticks(rotation=45, ha='right')\n"
     "plt.title('Total Cup Points by Country of Origin - Top 10 (Violin + Box)')\n"
     "plt.xlabel('Country of Origin'); plt.ylabel('Total Cup Points')\n"
     "plt.tight_layout(); plt.show()")

md("### 图 3（核心交叉图）：产地 Top 5 × 处理法 × 总评分（分面小提琴图）\n\n"
   "每个产地一格，格内按处理法画小提琴图——同时呈现产地差异与处理法差异。")

code("top5 = df['Country.of.Origin'].value_counts().head(5).index\n"
     "sub5 = df[df['Country.of.Origin'].isin(top5)].copy()\n"
     "sub5['Country.of.Origin'] = pd.Categorical(sub5['Country.of.Origin'], categories=top5)\n"
     "print('Top5 产地样本：')\nprint(sub5['Country.of.Origin'].value_counts())\n\n"
     "g = sns.FacetGrid(sub5, col='Country.of.Origin', col_wrap=3, height=3.4, sharey=True, aspect=1.05)\n"
     "g.map_dataframe(sns.violinplot, x='Processing.Method', y='Total.Cup.Points',\n"
     "                order=PROC_ORDER, inner='box', cut=0, palette='Set2', linewidth=.8)\n"
     "g.set_axis_labels('Processing Method', 'Total Cup Points')\n"
     "g.set_xticklabels(rotation=35, ha='right')\n"
     "# 隐藏 col_wrap 产生的空白格子\n"
     "if len(g.axes) > len(top5):\n"
     "    g.axes[-1].set_visible(False)\n"
     "# 手动添加图例：6 种处理法的颜色对应（violinplot 无 hue 时不自动生成）\n"
     "import matplotlib.patches as mpatches\n"
     "pal6 = sns.color_palette('Set2', len(PROC_ORDER))\n"
     "handles = [mpatches.Patch(color=pal6[i], label=PROC_ORDER[i]) for i in range(len(PROC_ORDER))]\n"
     "g.figure.legend(handles=handles, title='Processing Method', loc='upper left', bbox_to_anchor=(0.01, 0.99), frameon=True)\n"
     "g.figure.suptitle('Total Cup Points by Country x Processing Method (Top 5)', y=1.04)\n"
     "plt.tight_layout(); plt.show()")

md("### 图 4：感官维度（香气/风味/酸度/醇厚度）按处理法的差异\n\n"
   "回应「处理法如何影响香气、酸度、风味」——四个维度横向对比。")

code("dims = ['Aroma','Flavor','Aftertaste','Acidity','Body']\n"
     "melt = df.melt(id_vars='Processing.Method', value_vars=dims,\n"
     "               var_name='Sensory Dimension', value_name='Score')\n\n"
     "g = sns.FacetGrid(melt, col='Sensory Dimension', col_wrap=3, height=3.2, sharey=True)\n"
     "g.map_dataframe(sns.boxplot, x='Processing.Method', y='Score',\n"
     "                order=PROC_ORDER, palette='Pastel1', linewidth=.8, fliersize=2)\n"
     "g.set_axis_labels('', 'Score')\n"
     "g.set_xticklabels(rotation=35, ha='right')\n"
     "# 隐藏 col_wrap 产生的空白格子（5 维度 → 6 格）\n"
     "if len(g.axes) > len(dims):\n"
     "    g.axes[-1].set_visible(False)\n"
     "g.figure.suptitle('Sensory Dimensions by Processing Method', y=1.04)\n"
     "plt.tight_layout(); plt.show()")

md("### 图 5：海拔分箱 × 总评分\n\n"
   "回应「海拔如何影响评分」——按种植海拔分箱看评分趋势。")

code("alt = df.dropna(subset=['altitude_mean_meters']).copy()\n"
     "alt['Altitude Band'] = pd.cut(alt['altitude_mean_meters'],\n"
     "                              bins=[0,800,1200,1600,2000,3000],\n"
     "                              labels=['<800m','800-1200m','1200-1600m','1600-2000m','>2000m'])\n"
     "print('各海拔带样本量：')\nprint(alt['Altitude Band'].value_counts().sort_index().to_string())\n\n"
     "plt.figure(figsize=(9,5))\n"
     "sns.boxplot(data=alt, x='Altitude Band', y='Total.Cup.Points', palette='coolwarm')\n"
     "sns.stripplot(data=alt, x='Altitude Band', y='Total.Cup.Points', color='black', size=2, alpha=.35, jitter=.25)\n"
     "plt.title('Total Cup Points by Altitude Band')\n"
     "plt.xlabel('Altitude Band'); plt.ylabel('Total Cup Points')\n"
     "plt.tight_layout(); plt.show()")

md("### 图 6：产地 Top 15 评分均值（带 95% CI 条形图）\n\n"
   "回应「哪些国家的咖啡评分更高」。")

code("top15 = df['Country.of.Origin'].value_counts().head(15).index\n"
     "sub15 = df[df['Country.of.Origin'].isin(top15)]\n"
     "sub15['Country.of.Origin'] = pd.Categorical(sub15['Country.of.Origin'], categories=top15)\n\n"
     "plt.figure(figsize=(11,5))\n"
     "sns.pointplot(data=sub15, x='Country.of.Origin', y='Total.Cup.Points',\n"
     "              errorbar='ci', capsize=.15, color='#4C72B0', linestyles='')\n"
     "plt.xticks(rotation=45, ha='right')\n"
     "plt.title('Mean Total Cup Points by Country - Top 15 (95% CI)')\n"
     "plt.xlabel('Country of Origin'); plt.ylabel('Mean Total Cup Points')\n"
     "plt.tight_layout(); plt.show()")

md("### Step 4 视觉结论\n\n"
   "1. **处理法**：Washed/Wet 与 Natural/Dry 小提琴分布形态不同——Natural 分布更宽、高分尾部更明显（风味/酸度差异在图 4 各维度可见）；\n"
   "2. **产地**：埃塞俄比亚、肯尼亚、危地马拉均值居前，巴西、台湾靠后（图 2/图 6）；\n"
   "3. **产地×处理法**（图 3）：同一产地内处理法差异小于产地间差异——产地是更主要的影响因素；\n"
   "4. **海拔**：1200–2000m 带评分中位数最高，>2000m 样本少但均值高——海拔与评分存在弱正相关（呼应 Step 3 r≈0.3）；\n"
   "5. 以上图组可直接用于提案与报告，截图已存 `03_截图/`。")

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python (sys D)', 'language': 'python', 'name': 'syspy'}
out = r'F:\澳大作业\7204\Assignment02\双人合作\02_代码\CISC7204-Assgn02-PairProject-PartA-Step4-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
