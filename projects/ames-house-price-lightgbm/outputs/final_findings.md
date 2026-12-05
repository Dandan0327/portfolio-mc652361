
## 中文最终分析与结论

本项目题目保持为 **LightGBM-Based House Price Prediction in Ames, Iowa**。研究先比较八种模型类型，再检验 LightGBM 的编码、交互特征、目标编码、正则化、早停、线性叶子和纯 LightGBM 集成。

**最终模型与优化效果。** 最终选择 **LightGBM_rich_extra_trees**。全量固定五折的平均对数 RMSE 为 **0.12473**，低于 LightGBM 基线的 **0.13554**，相对降低 **7.97%**。全体折外预测的对数 RMSE 为 **0.12568**。最终方案按全体折外误差在本次全部候选中排第 **1**；最强非 LightGBM 参照是 **HistGradientBoosting**，五折平均误差为 **0.12619**。

**为什么没有直接采用开发集第一的集成。** 早期线性叶子集成在 80% 开发集领先，但全量五折上不够稳定。扩展对照后，全量 CV 选定的 LightGBM 配置更适合作为最终方案。更复杂的集成不一定更好，选择依据是同样本、同折、同指标的实际结果。

**模型解释。** 置换重要性较高的原始变量包括 **OverallQual, GrLivArea, TotalBsmtSF, Neighborhood, 2ndFlrSF**。质量、位置、面积与年代等属性是模型的主要信息来源。Gain 和输入敏感性图解释模型如何使用这些变量，不能被解读为翻修或改变某项属性的因果回报。

**可以得出的结论。** 在本次固定全量五折、本次对照配置和指定对数误差指标下，优化后的 LightGBM 排名领先。最终提交文件完全由 LightGBM 生成，没有使用其他模型家族替代研究核心。

**必须保留的局限。** 全量 CV 已参与选模；早期开发划分和后续 20% 切分都已参与整体开发，只能作重复使用数据的诊断，不能声称为独立测试成绩。



## Final analysis and conclusion

The title remains **LightGBM-Based House Price Prediction in Ames, Iowa**. Eight model types were compared, with further LightGBM experiments involving encoding, engineered features, regularisation, early stopping, linear leaves and LightGBM-only ensembles.

The final configuration is **LightGBM_rich_extra_trees**. Its mean log RMSE across the fixed full-data five folds is **0.12473**, compared with **0.13554** for baseline LightGBM, a relative reduction of **7.97%**. Its pooled OOF log RMSE is **0.12568**. It ranks **1** among the configurations examined by pooled OOF error. The strongest non-LightGBM reference is **HistGradientBoosting**, with mean five-fold log RMSE of **0.12619**.

The development-leading linear-leaf ensemble did not retain its advantage on full-data folds. A random-split LightGBM configuration was therefore selected instead. This demonstrates why a more complex ensemble should not automatically be assumed superior. Final predictions are produced exclusively by LightGBM.

Permutation importance highlights **OverallQual, GrLivArea, TotalBsmtSF, Neighborhood, 2ndFlrSF**. Feature importance and sensitivity explain model behaviour, not causal changes in property value.

Full-data CV was used for final selection, so it is not an independent test. Earlier development and 20% split diagnostics also reuse data involved in overall model development. 
