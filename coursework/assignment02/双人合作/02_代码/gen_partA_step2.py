# -*- coding: utf-8 -*-
"""生成 Part A 第二步 notebook：数据清洗"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(t):
    cells.append(nbf.v4.new_markdown_cell(t))

def code(c):
    cells.append(nbf.v4.new_code_cell(c))

md("# Assignment 02 双人项目 — Part A\n## Step 2：数据清洗\n\n"
   "**Student ID: mc65236**\n\n"
   "清洗目标：\n"
   "1. 剔除无效评分（Total.Cup.Points = 0）\n"
   "2. 海拔清洗（格式错误修正 + 英尺误标换算 + 异常值剔除）\n"
   "3. 国家名标准化\n"
   "4. 处理法 / 品种缺失值填充\n"
   "5. 输出清洗后 CSV（交给 B 做地图/仪表盘）")

code("import pandas as pd\nimport numpy as np\n\n"
     "SRC = r'F:\\澳大作业\\7204\\Assignment02\\双人合作\\01_数据\\arabica_data_cleaned.csv'\n"
     "df = pd.read_csv(SRC)\n"
     "print('原始行数:', len(df))")

md("### 1. 剔除无效评分记录")

code("before = len(df)\ndf = df[df['Total.Cup.Points'] != 0].copy()\n"
     "removed = before - len(df)\n"
     "print(f'剔除 0 分无效记录: {removed} 条')\nprint('剩余:', len(df))")

md("### 2. 海拔清洗（altitude_mean_meters）\n\n"
   "数据问题（Step1 已发现）：\n"
   "- `>3000m` 的 14 条中，多数是**英尺误标**（如 `3280` = 3280ft ≈ 1000m）\n"
   "- 少数是**解析放大错误**（如 `11000 metros`→1100、`1100.00 mosl`→110000、`1901.64`→190164）\n"
   "- `1800 meters (5900` 把英尺/米混算，正确值应为 1800m\n"
   "- `<100m` 的 18 条为脏文本（`1`、`1.2`、`12oo`）或明显无效\n\n"
   "清洗规则：① 依据原始文本修正可识别的解析错误；② `3000 < mean < 5000` 视为英尺 ×0.3048；③ 仍 <100m 或 >3000m 置为缺失。")

code("def clean_altitude(row):\n"
     "    mean = row['altitude_mean_meters']\n"
     "    if pd.isna(mean):\n"
     "        return mean\n"
     "    raw = str(row['Altitude']).lower() if pd.notna(row['Altitude']) else ''\n"
     "    # ① 可识别的解析/单位错误修正\n"
     "    if '11000 metros' in raw:\n"
     "        return 1100.0\n"
     "    if 'mosl' in raw and mean == 110000:\n"
     "        return 1100.0\n"
     "    if mean == 190164:\n"
     "        return 1901.64\n"
     "    if '1800 meters (5900' in raw:\n"
     "        return 1800.0\n"
     "    # ② 英尺误标：3000-5000 视为英尺换算为米\n"
     "    if 3000 < mean < 5000:\n"
     "        return round(mean * 0.3048, 1)\n"
     "    # ③ 无效低值\n"
     "    if mean < 100:\n"
     "        return np.nan\n"
     "    return mean\n\n"
     "df['altitude_mean_meters'] = df.apply(clean_altitude, axis=1)\n"
     "# 兜底：仍不合理 → 缺失\n"
     "mask = (df['altitude_mean_meters'] > 3000) | (df['altitude_mean_meters'] < 100)\n"
     "df.loc[mask, 'altitude_mean_meters'] = np.nan\n"
     "print('清洗后 altitude_mean_meters 统计：')\nprint(df['altitude_mean_meters'].describe())")

md("### 3. 国家名标准化")

code("country_map = {\n"
     "    'Tanzania, United Republic Of': 'Tanzania',\n"
     "    'United States (Hawaii)': 'United States',\n"
     "    'United States (Puerto Rico)': 'United States',\n"
     "    \"Cote d?Ivoire\": \"Cote d'Ivoire\",\n"
     "}\n"
     "df['Country.of.Origin'] = df['Country.of.Origin'].replace(country_map)\n"
     "print('标准化后国家数:', df['Country.of.Origin'].nunique())\n"
     "print(df['Country.of.Origin'].value_counts().head(8))")

md("### 4. 处理法 / 品种缺失填充")

code("df['Processing.Method'] = df['Processing.Method'].fillna('Unknown')\n"
     "df['Variety'] = df['Variety'].fillna('Unknown')\n"
     "df['Region'] = df['Region'].fillna('Unknown')\n"
     "print('处理法分布：')\nprint(df['Processing.Method'].value_counts())\n"
     "print('\\nVariety 缺失已填充为 Unknown')")

md("### 5. 清洗审计与保存")

code("audit = pd.DataFrame({\n"
     "    '指标': ['原始行数', '清洗后行数', '0分剔除', '海拔缺失(清洗前)', '海拔缺失(清洗后)', '国家数', '处理法类别'],\n"
     "    '数值': [before, len(df), removed, 227, int(df['altitude_mean_meters'].isnull().sum()), df['Country.of.Origin'].nunique(), df['Processing.Method'].nunique()],\n"
     "})\nprint(audit.to_string(index=False))\n\n"
     "OUT = r'F:\\澳大作业\\7204\\Assignment02\\双人合作\\04_交付\\arabica_clean_partA.csv'\n"
     "df.to_csv(OUT, index=False)\n"
     "print('\\n已保存:', OUT, '| 行数:', len(df))")

md("### 清洗结论\n\n"
   "- 剔除 1 条 0 分无效记录，清洗后 **1310 行 × 44 列**\n"
   "- 海拔：修正 4 类解析错误 + 7 条英尺误标换算，无效低值剔除；缺失 227 → 最终保留约 1084 条有效海拔\n"
   "- 国家名：36 → 34 个标准化国家（Hawaii/Puerto Rico 并入 United States）\n"
   "- 处理法 5 类 + Unknown；感官评分列（Aroma/Flavor/Acidity…）本就无缺失\n"
   "- 干净数据已输出到 `04_交付/arabica_clean_partA.csv`，供 B 做地图/仪表盘")

nb.cells = cells
nb.metadata['kernelspec'] = {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}
out = r'F:\澳大作业\7204\Assignment02\双人合作\02_代码\CISC7204-Assgn02-PairProject-PartA-Step2-mc65236.ipynb'
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('written:', out)
