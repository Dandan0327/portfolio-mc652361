# CISC7204 Assignment 02 双人合作项目 — 文件结构说明

> 选题：全球咖啡品質與產地特徵分析（Global Coffee Quality & Flavor Profile）
> 数据源：Coffee Quality Institute (CQI) 杯测数据（Kaggle volpatto 2018 版 / GitHub jldbc 仓库）
> 更新：2026-10-21

## 目录结构

```
双人合作/
├── README.md                 ← 本说明
├── 01_数据/                  ← 原始数据集（已下载）
│   ├── arabica_data_cleaned.csv   634.5 KB（1311 行 × 44 列）
│   └── robusta_data_cleaned.csv    13.6 KB（28 行，评分尺度不同，暂不使用）
├── 02_代码/                  ← A（本人）的代码
│   ├── gen_partA_step1~4.py       各 Step 的 notebook 生成脚本
│   └── CISC7204-Assgn02-PairProject-PartA-Step1~4-mc65236.ipynb   ← 4 个 notebook 已全部执行（0 错误）
├── 03_截图/                  ← 11 张图（Step3 五张 + Step4 六张，提案/论坛可用）
├── 04_交付/                  ← 交给 B 的交接包
│   ├── arabica_clean_partA.csv    ★ 清洗后数据（B 做地图/仪表盘用）
│   └── 交付说明_B接手.md          ★ 交接文档（清洗口径+重点字段+B 注意点）
└── 05_提案文档/              ← Pair Project Proposal 相关文档（未写，两人共同任务）
```

## Part A（本人负责）进度

| 步骤 | 内容 | 状态 | 产物位置 |
|---|---|---|---|
| Step 1 | 数据获取与初探 | ✅ 完成 | `02_代码/...PartA-Step1-mc65236.ipynb` |
| Step 2 | 数据清洗（剔除 0 分、海拔异常值修正、国家名标准化、缺失填充） | ✅ 完成 | `02_代码/...PartA-Step2-mc65236.ipynb` → 干净数据 `04_交付/arabica_clean_partA.csv` |
| Step 3 | EDA（描述统计、相关性热力图、海拔×评分、产地/处理法对比） | ✅ 完成 | `02_代码/...PartA-Step3-mc65236.ipynb`（5 图，0 错误）；图导出至 `03_截图/Step3_*.png` |
| Step 4 | 静态图（处理法小提琴、产地 Top10 小提琴、产地×处理法分面图、感官维度、海拔分箱、产地均值） | ✅ 完成 | `02_代码/...PartA-Step4-mc65236.ipynb`（6 图，0 错误）；图导出至 `03_截图/Step4_*.png` |
| Step 5 | 产出交付（交接包：干净数据 + 交付说明） | ✅ 完成 | `04_交付/arabica_clean_partA.csv` + `04_交付/交付说明_B接手.md` |

## 数据要点（Step1 初探结论）

- Arabica **1311 行 × 44 列**；总分均值 82.12（0–90.58），存在 **1 条 0 分无效记录**（Step2 剔除）
- 产地 36+ 国：墨西哥 236、哥伦比亚 183、危地马拉 181、巴西 132…
- 处理法：Washed/Wet 812、Natural/Dry 251、Semi-washed 56、Other 26、Pulped natural/honey 14
- 海拔：原始文本为脏数据（范围/英尺/文字混杂），已有解析列 `altitude_mean_meters`（缺失 227，需查异常值）
- 关键缺失：Lot.Number 1041、Farm.Name 356、Variety 201、Processing.Method 152

## 运行环境

- 数据分析（无绘图）：`D:\Anaconda\envs\CISC7204_BonusAssgn_ENV\python.exe`（pandas 3.0.6）
- **绘图（Step 3 起）**：`D:\python\python.exe`（matplotlib 3.10.1 + seaborn 0.13.2 + pandas 2.2.3）
  - ⚠️ 原因：CISC7204 env 的 matplotlib 渲染崩溃（0xC06D007F DLL 缺失），conda 重装亦无效；D:\python 自带完整绘图栈
  - Step 3+ 的 notebook 用注册 kernel `syspy`（D:\python）执行
