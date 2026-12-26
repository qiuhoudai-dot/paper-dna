# 练习 01 · 能用本院急诊记录做这项预测吗？

## 论文线索

Kaeppeli 等，Validation of the Clinical Frailty Scale for Prediction of Thirty-Day Mortality in the Emergency Department. Annals of Emergency Medicine, 2020. [PMID 32336486](https://pubmed.ncbi.nlm.nih.gov/32336486/) · [DOI](https://doi.org/10.1016/j.annemergmed.2020.03.028)

以下为公开摘要的中文概述。

- Study objective 提及临床衰弱量表（CFS）对 30 天死亡等结局的预测价值。
- Methods 描述单中心前瞻性观察，连续纳入 65 岁及以上急诊患者，死亡关联采用 Cox 回归。
- Results 报告分析 2,393 人，死亡 128 人。摘要不足以确定分诊结束是否为评分截止时点。

## 我的新问题

对年满 65 岁的急诊患者，分诊结束时能获得的 CFS 能否区分从分诊结束起 30 天内死亡的风险？先评估固定时限的区分度。无需复现原论文的所有分析。

## 虚构字典

两套数据均来自连续急诊就诊记录，包含就诊代号 visit_id、年龄 age_years 和分诊完成时间 triage_end。同一患者可能多次就诊。除下表外暂无更多信息。

| 字段 | 字典 A | 字典 B |
| --- | --- | --- |
| cfs | 分诊完成前评估，分诊时可查 | 仅在存活出院当天首次评估 |
| death | 从分诊完成起 30 天内的死亡，登记覆盖院内外，失访另标 | 本次住院期间是否死亡，不追踪出院后事件 |
| followup | 已随访天数及失访标记 | 无 |

请分别判断两套字典能支持什么，列明还需要验证的条件。
