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

## 继续试 C 和 D

用 SKILL.md 末尾的条件逐项改动，比较分诊时人工查阅与电子系统调用。若改用 D，列出与原问题不同的人群和随访起点。

---

# 练习 02 · 能从基础研究借来一个急诊课题吗？

## 论文线索

Sun 等，[Spatiotemporal multiomics uncover tumor ecosystem dynamics during metastatic colonization](https://doi.org/10.1126/science.adz7928)，Science，2026。以下为论文内容的简要概述，无须下载全文。

- 图 1–2 通过多个阶段的组织和细胞观察，刻画早期短暂状态以及周围环境的变化。不同时间的切片不能单独证明同一个细胞经历了全部阶段。
- 图 3–5 将不同阶段的功能证据与观察对应起来。讨论部分还引用了谱系追踪的结果。临床样本部分包含人类转移组织的比较，未对同一名患者逐阶段连续取样。

## 换到一个新场景

我关心急诊留观患者。第 6 小时血压都回到了正常范围，之前短暂出现过低血压的人，此后是否更容易转入 ICU？以下设定是虚构的，阈值仅供选题练习，不是诊疗标准。

- 目标人群为 18 岁以上、入留观时与第 6 小时收缩压均 ≥100 mmHg、到第 6 小时仍在留观且尚未转入 ICU 者。每人取首次符合条件的留观。固定在第 6 小时做判断。
- 比较第 2 或第 4 小时至少一次收缩压低于 90 mmHg 与两次均不低于 90 mmHg 者。只讨论在这些时点记录到的下降。
- 观察第 6 小时之后至入留观第 24 小时内首次转入 ICU。先比较两组风险。若评估预测增益，在同一验证集比较基线模型和加入既往下降信息后的模型。

| 虚构资料 | 记录 |
| --- | --- |
| 甲 | 有 patient_id、visit_id、age、start_time、留观离开时间及去向，sbp_0、sbp_2、sbp_4、sbp_6 均有时间戳，单位 mmHg，当时可查。icu_time、death_time 及失访标记覆盖前 24 小时，院外去向有追踪。 |
| 乙 | 与甲相同，但只有 sbp_0、sbp_6，没有任何中间测量。 |
| 丙 | 与甲相同，但只写有多次血压，具体测量时刻和可查时间不明。 |

## 提问

这篇基础研究里哪种比较值得学？新研究不能照搬什么？逐库给出依据、追问和放弃条件。若在第 4 小时已经转入 ICU，能进入第 6 小时预测队列吗？实际事件可能受到哪些临床决策影响？

## 自测答案

可以学的是寻找终点快照看不见的历史差异。人群风险分层不能验证细胞机制。甲可进入核查，需检查缺测、早期转出、死亡竞争事件、转入标准与床位差异。乙当前不支持原问题，可另问第 6 小时血压与后续转入 ICU 的关系。丙证据不足，要核实带时间戳的测量和实际可查时间。第 4 小时已转入者应单独报告，不计入第 6 小时仍在留观的队列。不能把低频测量间的未知状态写成全程稳定。

# 练习 03 · 去重后就能说有创新吗？

下列条目均为离线测试用虚构数据，不能用作参考文献。可将代码块保存为 UTF-8 文件 records.json，运行 `python pubmed.py --input records.json`。

```json
[
  {"title":"Transient hypotension in observation care","doi":"10.9999/paperdna.demo","year":2025,"abstract":"Adults in observation units. We assessed ICU transfer after hour six in patients with previously documented low pressure."},
  {"title":"Transient hypotension in observation care.","doi":"https://doi.org/10.9999/PAPERDNA.DEMO","year":2025},
  {"title":"Transient hypotension in observation care","year":2024,"abstract":"Paediatric patients. The outcome was discharge by hour six."}
]
```

先比文献，再比选题。头两条 DOI 归一后相同，核对相同元数据后按一篇计。第三条同名但年份、人群和结局不同，单独保留待核实。第一条与练习 02 有重合，摘要没有给出具体的采样方案和阈值，无法断言题目相同或有创新。这次仅离线比较，未查新。
