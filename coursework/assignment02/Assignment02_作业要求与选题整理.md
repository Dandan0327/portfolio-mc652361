# CISC7204 Assignment 02 — 作业要求与选题整理

> 整理日期：2026-10-21（Wed）
> 适用：26-1-CISC7204-001-E（Class E）
> 作业性质：**Group (2 Pax) 双人合作**｜截止：**2026OCT25（周日）23:00**

---

## 一、作业原文要求（Assignment 02）

### 1. 作业基本信息

- **名称**：CISC7204 Assignment 02 - Group (2 Pax) Work
- **截止**：2026OCT25 Sunday 11:00 pm
- **性质**：双人（2 Pax）小组作业；但页面明确"每个学生都有义务提交自己的部分"（each student is obliged to submit his or her work），论坛帖子也各自发。

### 2. 作业目标（原文概述）

> 数据科学/数据分析最重要的技能之一，是用**可视化讲好数据故事**。本作业学习用 Python 数据可视化库（**Matplotlib、Seaborn、Folium、Plotly & Dash**）把看似无意义的数据变成传达洞察的图表，涵盖 Waffle Charts、Area Plots、Histograms、Bar Charts、Pie Charts、Scatter Plots、Word Clouds、Choropleth Maps 等，并创建交互式仪表盘。完成后为 Semester Project 打基础。

### 3. 作业结构：两部分

| 部分 | 内容 | 谁做 |
|---|---|---|
| Part 1 | 数据可视化 5 个 Module 的 Lab 练习 | 各自完成 + 论坛发帖 |
| Part 2 | **Revised Project Proposal（Pair Work）**——双人项目提案 | 两人合作 |

### 4. Part 1：五个 Module 的 Lab 明细

| Module | Lab | 内容 | 产物 |
|---|---|---|---|
| **01** | Lab 01 | Exploring and Pre-processing a Dataset using Pandas | .ipynb |
| | Lab 02 | Introduction to Matplotlib and Line Plots | .ipynb |
| **02** | Lab 01 | Area Plots, Histograms, and Bar Charts | .ipynb |
| | Lab 02 | Pie Charts, Box Plots, Scatter Plots, and Bubble Plots | .ipynb |
| | Lab 03 | Plotting Directly with Matplotlib | .ipynb |
| **03** | Lab 01 | Waffle Charts, Word Clouds, and Regression Plots | .ipynb |
| | Lab 02 | Creating Maps and Visualizing Geospatial Data | .ipynb |
| **04** | Lab 01 | Plotly Basics（Scatter/Line/Bar/Bubble/Histogram/Pie/Sunburst） | .ipynb |
| | Lab 02 | Dash Basics（HTML and Core Components） | .zip 项目空间 |
| | Lab 03 | Add Interactivity（User Input and Callbacks） | .zip |
| | Lab 04 | Flight Delay Time Statistics Dashboard | .zip |
| **05 Practice** | Lab 01 | Analyzing wildfire activities in Australia | .ipynb |
| | Lab 02 | Creating Dashboards | .zip |
| **05 Final** | Lab 01 | Visualizations with Matplotlib, Seaborn and Folium | .ipynb |
| | Lab 02 | Creating Dashboard using Plotly and Dash | .zip |

> 数据文件：各 Module 的 lab ipynb 或网页链接内提供。

### 5. 论坛发帖要求（必须做，是得分证据）

- 在**对应 Module 的个人论坛**发帖，帖子标题：
  `My Upload of Completed ipynb notebooks and zipped project space for Module X`（X = 01–05）
- 截图要求：每个 Lab 的**主要任务**都要截（Python 代码 + 执行输出），截图尺寸要适当（太小/太大都会零分）
- 帖子要像"讲故事"一样呈现：目标 → 任务 → 输入/处理数据 → 输出

### 6. 提交要求（3 个提交链接，均 10/25 23:00 截止）

1. **Module 5 Practice Project**：提交 `CISC7204 Assgn02 Module 05 - PracticeProjLab01 Student ID Your Name.ipynb` + `...Lab02 ...zip`
2. **Module 5 Final Project**：提交 `CISC7204 Assgn02 Module 05 - FinalProjLab01 Student ID Your Name.ipynb` + `...Lab02 ...zip`
3. **Pair Project Proposal（双人提案）**：提交 **一份 MS-Word（2–5 页 A4）**：
   - 封面含：两位成员的学生 ID、姓名、课程代码、课程名称、作业项
   - 文件名：`CISC7204-Assgn02-PairXX-RevisedProjectProposal.docx`（XX = 班级内 Pair 编号）

### 7. Notebook 命名规范（Part 1 全部 lab）

- Module 01: `CISC7204 Assgn02 Module 01 - Lab01 Student ID Your Name.ipynb` / `Lab02 ...`
- Module 02: `CISC7204 Assgn02 Module 02 - Lab01/02/03 ...`
- Module 03: `CISC7204 Assgn02 Module 03 - Lab01/02 ...`
- Module 04: `CISC7204 Assgn02 Module 04 - Lab01.ipynb`、`Lab02/03/04.zip`
- Module 05 Practice: `CISC7204 Assgn02 Module 05Practice - Lab01.ipynb` / `Lab02.zip`
- Module 05 Final: `CISC7204 Assgn02 Module 05Final - Lab01.ipynb` / `Lab02.zip`

### 8. 注意事项（原文 Cautions）

- 没在指定提交链接提交、或提交到错误链接、或截止前未提交 → **零分**
- 没在指定论坛发帖、或发到错误论坛 → **零分**
- 即使作业是 pair/team，**每个学生也要各自提交自己的部分**
- 可选：GitHub 仓库 `cisc7204-Assgn02-2026-StudentID`，可计入 Data Science Portfolio 加分

---

## 二、选题原文（用户选定 — 选题二）

> **选题二：全球咖啡品質與產地特徵分析（Global Coffee Quality & Flavor Profile）**

- **領域與地區**：農業、食品科學、全球貿易（拉丁美洲、非洲、亞洲主要咖啡產國）
- **研究問題**：
  「咖啡豆的產地、海拔高度、加工處理法（如水洗、日曬）如何影響其杯測評分（如香氣、酸度、風味）？哪些國家的特定品種在國際市場上性價比最高？」
- **為什麼適合這個專案**：
  - **趣味性高**：資料集來自 Coffee Quality Institute (CQI) 的真實評測數據，非常適合做深入的探索性數據分析（EDA）。
  - **視覺化發揮空間大**：
    - Matplotlib/Seaborn 繪製小提琴圖（Violin plots）與箱形圖，比較不同處理法對評分的影響
    - Folium 製作全球咖啡產國的分佈地圖與平均評分氣泡圖
    - Plotly/Dash 建立多維度篩選器，讓使用者依據「產國、香氣分數、海拔高度」動態檢視咖啡品質排名

### 选题数据源（已核实）

- **Kaggle：Coffee Quality database from CQI（volpatto，2018 版）** ← 推荐
  - Arabica ~1311 行 + Robusta 28 行，国家覆盖广（墨西哥 18%、哥伦比亚 14%、埃塞俄比亚…）
  - 字段：Country of Origin、Altitude、Processing Method、Aroma/Flavor/Acidity/Body 等感官评分、Total Cup Points（100 分制）、缺陷数等
- Kaggle：Coffee Quality Data (CQI May-2023)（fatihb）：仅 207 行，台湾样本占 29%，偏斜，**不推荐**
- ⚠️ 无市场价格字段 → "性价比"需改写为可操作指标（详见下方注意事项）

---

## 三、作业怎么写与要求梳理

### 1. 时间线（10/21 起，10/25 截止，约 4 天）

| 时间 | 事项 |
|---|---|
| 10/21–22 | 定选题、写**提案初稿**（两人）、下载数据、A 开始清洗数据 |
| 10/22–23 | 提案定稿提交（Pair Project Proposal）；Module 01–03 的 Lab + 论坛帖 |
| 10/23–24 | Module 04–05 的 Lab + 论坛帖；Final Project + Practice Project 提交 |
| 10/24–25 | 全部提交链接交齐、逐个核对 |

> 优先级建议：**提案（双人合作部分）最先定稿**，因为 Lab 个人可以随时补，而提案要两人配合。

### 2. 双人分工（已定）

| 成员 | 负责 | 对应课程技能 |
|---|---|---|
| **A（我）** | 数据清洗 + EDA + Matplotlib/Seaborn 静态图（产地 × 处理法 × 评分 小提琴/箱形图） | Module 01/02/03 |
| **B（队友）** | Folium 地图 + Plotly/Dash 仪表盘 | Module 03/04 |
| **共同** | 写提案文档（Pair Project Proposal，Word 2–5 页） | — |

> 依赖关系：B 的地图/仪表盘要用 A 清洗后的数据 → A 先出干净数据（CSV），B 等数据时先搭框架。

### 3. 提案文档（Pair Project Proposal）怎么写

Word 2–5 页 A4，文件名 `CISC7204-Assgn02-PairXX-RevisedProjectProposal.docx`，建议结构：

1. **封面**：课程代码/名称、作业项、两人 Student ID + 姓名、日期
2. **选题背景与意义**：为什么选咖啡品质分析（真实数据、贸易背景、数据讲故事）
3. **研究问题**（明确、可回答）：
   - 产地/海拔/处理法如何影响杯测评分？
   - 哪些国家/品种在"高评分"维度上表现突出（性价比改写成可操作指标）
4. **数据来源与说明**：CQI 数据（Kaggle volpatto 2018 版），字段、样本量、局限
5. **方法与技术路线**：
   - 数据清洗（海拔清洗、处理法标准化、Arabica/Robusta 分离）
   - EDA + 静态图（Matplotlib/Seaborn）
   - 地图（Folium）+ 交互仪表盘（Plotly/Dash）
6. **可视化设计**（3 类图表分别说明）
7. **分工表**（A/B 各自负责什么）
8. **预期产出与时间安排**

### 4. A 部分（我的部分）落地步骤

1. **数据获取**：下载 Kaggle `arabica_data_cleaned.csv`（volpatto 版）
2. **数据清洗**：
   - 只用 Arabica（Robusta 评分尺度不同，剔除）
   - 海拔：解析区间文本（如 "1700-1930"）、单位换算（英尺→米）、异常值（>3000m / <100m）标缺失
   - 国家名标准化（"Tanzania, United Republic Of" → "Tanzania" 等）
   - Processing Method 归类（Washed/Natural/Semi-washed/Pulped natural/Honey）
   - 缺失值处理（感官评分列、海拔列）
3. **EDA**：描述统计、缺失分布、相关性（海拔×评分、感官维度间相关）、产地/处理法分布
4. **静态图（Matplotlib/Seaborn）**：
   - 小提琴图/箱形图：产地 × 处理法 × Total Cup Points（及香气/酸度/风味分维度）
   - 散点图：海拔 × 评分（带回归线）
   - 热力图：感官评分相关性
5. **输出**：清洗后数据 CSV（交给 B）+ 一个完整 notebook（含代码与输出，供论坛/提交）

### 5. 注意事项与坑

- **"性价比"改写**：CQI 数据无价格 → 用"高评分 + 样本规模/常见度"或明确标注局限
- **海拔清洗是关键加分项**：原始数据单位混乱，好好写清洗逻辑
- **Arabica 与 Robusta 不能混比**
- 论坛帖子和提交链接**都不能漏**，命名严格按模板
- 提案 10/25 截止，**优先与队友对齐**

---

*文档结束。祝顺利！*
