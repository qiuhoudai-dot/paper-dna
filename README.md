# PaperDNA · 这篇论文能用我的数据做吗？

**读懂研究思路之后，先确认自己的数据能不能回答同一个问题。**

A Codex skill for checking whether a clinical prognosis study can be adapted to a new dataset. Compare the prediction time, outcome window and population before writing analysis code.

## 先做一道题

分诊结束时，用临床衰弱量表（CFS）预测老年急诊患者未来 30 天的死亡风险。哪份数据值得继续核查？

| 同名字段 | A | B |
| --- | --- | --- |
| cfs | 分诊完成前测量，当时可用 | 存活出院当天首次测量 |
| death | 分诊后 30 天院内外死亡，另标失访 | 本次住院死亡 |

<details>
<summary>点开看答案和反例</summary>

**仅 A 通过初筛。** B 的评分在分诊时还不存在，住院期间死亡的患者也没有出院评分。第 5 天出院、第 12 天死亡的患者会被 B 漏掉。补齐前一个问题仍无法解决后一个。

A 还需要核对评分缺失、失访、有效事件数和重复就诊。只凭就诊编号无法判断同一个人来了几次。
</details>

设计灵感来自 [Kaeppeli 等的公开摘要](https://pubmed.ncbi.nlm.nih.gov/32336486/)。分诊预测时点为本练习设定，字典均为虚构。下载后双击 index.html 可以离线答题。

## 两种试法

**免安装**　将 [SKILL.md](SKILL.md) 和 [demo.md](demo.md) 放到同一个工作目录，在 Codex 中输入下面这句。

> 请读取 SKILL.md，按照其中的方法评估 demo.md。给出两份字典各自的判断、证据和最值得核查的一件事。

**作为技能使用**　将含 SKILL.md 的文件夹命名为 paper-dna，复制到个人技能目录 ~/.agents/skills/ 下，重新打开 Codex。若目录已存在，请先核对已有版本。示例提问如下。

> $paper-dna 请对照这篇预后研究的摘要和去标识字段字典，检查我的新问题能否回答。区分论文报告的事实、我的新设定和待核实之处。

## 哪些场景能用

适合临床预后研究选题初筛。只提供摘要时，评分精确时点等细节可能需要查全文。本版本不自动连接医院数据库，不证明课题新颖性，不提供患者个体诊疗决策。

欢迎用虚构案例提交 Issue。写明目标人群、预测时点、字段定义、你的判断和工具判断有何不同。请勿上传患者记录、院内截图、内部数据字典或未发表稿件。
