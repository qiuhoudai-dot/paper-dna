![PaperDNA · 读完一篇论文，怎么变成自己的课题？](cover.svg)

# PaperDNA · 从论文到可检验的课题

**给 Codex 一篇论文和你的研究方向，看看哪一步值得借鉴、手里的资料能不能做、已有研究做到了哪里。**

A Codex skill for turning clinical and basic science papers into testable questions, checking dataset fit and screening related work.

[在线试一题](https://qiuhoudai-dot.github.io/paper-dna/) · [下载项目 ZIP](https://github.com/qiuhoudai-dot/paper-dna/archive/refs/heads/main.zip) · [读案例](demo.md) · [查看技能](SKILL.md) · [历史版本](https://github.com/qiuhoudai-dot/paper-dna/releases)

## 如果第 6 小时血压一样，之前的变化还重要吗？

一篇关于肿瘤转移的[基础研究](https://doi.org/10.1126/science.adz7928)启发了一个观察角度。只看最后一个时点，容易漏掉之前短暂出现的状态。把这个思路借到急诊，可以问一个新问题。

> 对第 6 小时仍在留观、血压已达同一标准的成年人，第 2 或第 4 小时记录过低血压的人，此后到第 24 小时是否更常转入 ICU？

这是待验证的选题示例。迁移的是观察方法，论文没有证明这两种疾病具有相同机制。下面三份资料均为虚构。

| 手中有什么 | PaperDNA 的判断 | 接下来做什么 |
| --- | --- | --- |
| 四个时点的血压和后续转入时间 | 可进入核查 | 查漏测、早期转出和事件数 |
| 只有入留观和第 6 小时的血压 | 当前不支持 | 补中间记录或另问第 6 小时的风险 |
| 只知道测了多次，时间不明 | 证据不足 | 先核实何时测量、何时能看到 |

## 第一次用

1. 下载 ZIP 并解压。只想答题可以双击 `index.html`，手机也可打开上面的在线练习。网页不接收论文。
2. **在 Codex 中打开能看到 SKILL.md 和 demo.md 的文件夹**，新建对话，复制下面这句。试跑无需安装 Python 或额外技能。

```text
请读 SKILL.md 和 demo.md 的练习 02。先用三句话讲清哪些思路能借、哪些证据不能照搬，再逐库判断。假如只有乙库，还能研究什么？先不联网。
```

3. 换成自己的资料，按需替换括号。暂时没有数据时先列出需要核实的条件。

```text
请按 SKILL.md 帮我从论文想课题。
公开摘要或我有权使用的论文【粘贴摘要或指定文件】
研究方向【想解决的实际问题】
资料说明【人群、能看到的指标和时间、随访到何时，可留空】
指出原文最有启发的比较和依据，给我一个值得讨论的问题、一个可能推翻它的结果和一条放弃条件。资料不够时直接说明。
```

长期使用可将解压目录改名为 `paper-dna`，放入 `~/.agents/skills/`，重开 Codex 后用 `$paper-dna` 调用。已有同名目录请先核对版本。

## v0.3.0 · 再往前走一步

- **读图找证据**　分别处理临床预测和基础研究。区分作者发现、可借鉴的比较和你的新设想。
- **跨疾病、跨学科选题**　解释哪些对象能比较、哪些类比失效，按每份数据的时间和定义判断。旧版急诊衰弱评分 A–D 练习仍可用。
- **文献查新和选题去重**　联网可用时筛选相近研究。先查重复记录，再比较人群、时点、对照、结局和研究目的。记录实际检索范围、失败和未核实的问题。

### 可选的 PubMed 工具

安装 Python 3.9 或更高版本后，可在项目目录直接运行。无需第三方包。第一条命令会把检索词发送到 NCBI，请只用公开关键词。第二条只读本地数据，示例见 [练习 03](demo.md)。

```sh
python pubmed.py --query "frailty AND emergency department" --limit 10
python pubmed.py --input records.json
```

输入文件是由文献记录组成的 UTF-8 JSON 数组，可含 title、year、doi、pmid 和 abstract。输出保留原始记录，标记可能重复或信息冲突的行。检索默认按相关性取前 10 条，最多 100 条，返回总量和截断标记。脚本不会自动判断选题是否新颖。

也可把这段请求发给 Codex。

```text
请按 SKILL.md，用公开关键词在 PubMed 初筛相近研究，记录日期、检索式、命中和实际阅读范围。给出最接近的研究与关键差异。无法联网就只给检索式，不编造结果。
```

PaperDNA 用于研究设计初筛。它不直接读取医院数据库，有限检索不能证明首创。请勿在公开 [Issue](https://github.com/qiuhoudai-dot/paper-dna/issues/new) 提交患者明细、内部字典或未公开稿件。反馈请使用虚构场景。
