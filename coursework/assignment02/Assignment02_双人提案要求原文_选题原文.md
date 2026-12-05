# CISC7204 Assignment 02 — 双人合作部分（Pair Project Proposal）要求原文 + 选题原文

> 以下内容为页面原文照录，未做改写。

---

## 一、作业页（Assignment 02）中的双人提案部分原文

> 来源：https://ummoodle.um.edu.mo/mod/page/view.php?id=1241003
> （页面内 "Revised Project Proposal - Pair Work" 一节）

```
Revised Project Proposal - Pair Work

Proposal Ideation
Proposal Guideline

Submission Links

There are three submission links for this Assignment 01:

CISC7204 Submission Link for Module 5 Practice Project in Assignment 02 - Due on 2026OCT25 11:00 pm
Here you need to submit the completed Jupyter Notebook (.ipynb) or zipped project spaces with the relevant dataset(s):
"CISC7204 Assgn02 Module 05 - PracticeProjLab01 Student ID Your Name.ipynb"
"CISC7204 Assgn02 Module 05 - PracticeProjLab02 Student ID Your Name.zip"

CISC7204 Submission Link for Module 5 Final Project in Assignment 02 - Due on 2026OCT25 11:00 pm
Here you need to submit the completed Jupyter Notebook (.ipynb) or zipped project spaces with the relevant dataset(s):
"CISC7204 Assgn02 Module 05 - FinalProjLab01 Student ID Your Name.ipynb"
"CISC7204 Assgn02 Module 05 - FinalProjLab02 Student ID Your Name.zip"

CISC7204 Submission Link of Pair Project Proposal - Due on 2026OCT25 11:00 pm
Here you need to submit one MS-Word document (2 to 5 A4 pages) - your revised pair project proposal prepared based on the Proposal Ideation and the Proposal Guideline

The proposal front page should include student IDs and names of the two pair members, together with some housekeeping information (course code, course title, coursework item)

Your document should be named "CISC7204-Assgn02-PairXX-RevisedProjectProposal.docx", where XX is the pair number in your CLASS.
```

---

## 二、Proposal Ideation（选题构思）原文

> 来源：https://ummoodle.um.edu.mo/mod/page/view.php?id=1155161

```
Preliminary Project Proposal - Ideation

The best way to learn about data science is to work on a project you are interested in. Is there a question like, "Do first babies arrive late," that you want to investigate?

Think about questions you find personally interesting, or items of conventional wisdom, or controversial topics, or questions that have political consequences, and see if you can formulate a question that lends itself to statistical inquiry.

Look for data to help you address the question. Governments are good sources because data from public research is often freely available. Good places to start include http://www.data.gov/, and http://www.science.gov/, and in the United Kingdom, http://data.gov.uk/.

Two of the favorite data sets are the General Social Survey at http://www3.norc.org/gss+website/, and the European Social Survey at http://www.europeansocialsurvey.org/.

If it seems like someone has already answered your question, look closely to see whether the answer is justified. There might be flaws in the data or the analysis that make the conclusion unreliable. In that case you could perform a different analysis of the same data, or look for a better source of data.

If you find a published paper that addresses your question, you should be able to get the raw data. Many authors make their data available on the web, but for sensitive data you might have to write to the authors, provide information about how you plan to use the data, or agree to certain terms of use. Be persistent!

Requirements

You must state the region and the domain category that your data sets are about (e.g., Ann Arbor, Michigan, United States and sports or athletics).
You must state a question about the domain category and region that you identified as being interesting.
You must provide at least two links to available datasets. These could be links to files such as CSV or Excel files, or links to websites which might have data in tabular form, such as Wikipedia pages.
OPTIONAL: You may upload an image which addresses the research question you stated.
You must contribute a short (1-2 paragraph) written justification of how your visualization addresses your stated research question.
OPTIONAL: You may provide the Jupyter Notebook file (.ipynb) with Python 3 coding to verify your work (visual produced) with the related datasets.
Your must provide the essential information of your proposal based on the project guideline indicated.
```

---

## 三、Proposal Guideline（提案指南）原文

> 来源：https://ummoodle.um.edu.mo/mod/page/view.php?id=1155158

```
Project Proposal Guideline

The following guideline should help you complete your project proposal besides the ideation indicated. It is composed of several essential components to be integrated into your proposal:

Project Topic Name
Project Purpose
Project Tasks
Project Criteria for Success
Project Collaboration

Project Title

You need to choose a suitable title for your project, and the title should be accompanied by a precisely written question to pinpoint what your project aim is all about.

Purpose

You need to provide the following project-related information:

Outcomes - Describe how this propject connects to your course learning outcomes, the major and/or to your future study or career planning.
Skills - This project will help you practice the following skills that are essential to your success in this course / in this field / in professional life.
Knowledge - This project will help you to become familiar with the following important content knowledge in this discipline.

Tasks

You need to describe what you should do to complete this project. You need to include some specific steps and deliverables.

You need to describe any guides and worksheets, and requirements to be fulfilled, in order to accomplish the project work.

Criteria for Success

You need to define the characteristics of some successful finished product(s) or deliverable(s).

You also need to indicate whether you will provide a rubric, annotated examples of these characteristics, some checklist, or others such as a final visual to help tell your story with data collected, analyzed, and interpreted.

Collaboration Issues

For team-based project:

Indicate the expected division of work among members of a team
Indicate the ground rules conceived for group-based project work
Indicate the group structure such as who to take up the role(s) of a project coordinator, project scribe, project progress tracker, and project liasion througout the project period.
```

---

## 四、选题原文（已选定 — 选题二）

> 选题二：全球咖啡品質與產地特徵分析（Global Coffee Quality & Flavor Profile）

```
領域與地區：農業、食品科學、全球貿易（拉丁美洲、非洲、亞洲主要咖啡產國）

研究問題：
「咖啡豆的產地、海拔高度、加工處理法（如水洗、日曬）如何影響其杯測評分（如香氣、酸度、風味）？哪些國家的特定品種在國際市場上性價比最高？」

為什麼適合這個專案：
- 趣味性高：資料集來自 Coffee Quality Institute (CQI) 的真實評測數據，非常適合做深入的探索性數據分析（EDA）。
- 視覺化發揮空間大：
  - 使用 Matplotlib/Seaborn 繪製小提琴圖（Violin plots）與箱形圖，比較不同處理法對評分的影響。
  - 使用 Folium 製作全球咖啡產國的分佈地圖與平均評分氣泡圖。
  - 使用 Plotly/Dash 建立多維度篩選器，讓使用者依據「產國、香氣分數、海拔高度」動態檢視咖啡品質排名。
```

---

*原文合集结束。*
