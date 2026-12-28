---
slug: "aigc-reduce"
name: "AIGC Reduce"
repo: "xiaofenggan01/aigc-reduce"
category: "audit"
category_label: "自查与核验"
scenario_key: "ai-tone-reduction"
scenario: "我的稿子读起来**一眼 AI 味**，模板句和机械过渡满天飞"
license: "MIT"
license_status: "declared"
install: "按 README 装入 skills 目录，跑 scripts/aigc_scan.py"
os: ["any"]
requires: ["Python 3"]
limits:
  - "不承诺任何检测分数：确定性替换仅挪约 0.01"
  - "40% 修改率是无公开支持的经验目标"
  - "不能替代 AI 使用披露"
  - "不锁定限定词与因果强度：把「可能」删掉、把「相关」写成「显著相关」，改完自己要逐条 diff"
claims_checked:
  - claim: "72 个 AI 高频词"
    verdict: "partial"
    evidence: "实际按 11 类模式组织，每类下列高危词与替换示例"
  - claim: "降低 AIGC 查重率"
    verdict: "partial"
    evidence: "仓库自述：降分靠重写，换词只挪 0.01"
stars: 1074
last_push: "2026-12-12"
status: "active"
verified_by: "steven"
verified_at: "2026-12-23"
related:
  anti-defensive-writing: "治立场弱；两个一起用要先立主张再降机器味，并用 diff 守住限定词"
---

# aigc-reduce

**处境**：我的稿子读起来**一眼 AI 味**，模板句和机械过渡满天飞

## 交付什么

- **来源**：[`xiaofenggan01/aigc-reduce`](https://github.com/xiaofenggan01/aigc-reduce)（MIT，974★，2026-05 建仓、2026-12-12 仍在更新）
- **简介**：中英双轨的**学术论文润色 / 去 AI 痕迹** skill。**中文轨**：`scripts/aigc_scan.py` 按知网 3.0 / 万方 / PaperPass 的检测思路扫 **9 个维度**（其中 8、9 是「降重过度」预警：语体被改口语、术语被轮换），再走**三轮协议**——① 去 AI 痕迹（减法，动手前先划 protected spans：引用编号、图表公式、数据百分比、术语定理、直接引语**原样保留**）② 优化学术语体 ③ Anti-AI 审计（复核事实、数据、参考文献没被改动）。**英文轨**独立：只读 `references/en/`、只跑 `aigc_scan_en.py`，并有 6 条铁律。
- **真正的看点——它比推文诚实得多**：`SKILL.md` 英文轨直接写了「不承诺任何分数」「确定性替换在 12 篇摘要的试点里只挪动约 0.01」「Turnitin 70% → 20% 需要翻转约 51% 的句子，那是重写不是润色」「人类论文只要过一遍『可读性优化』，75–85% 会掉进 AI 类」，并明令禁止用零宽字符、同形字、堆破折号、无意义同义词轮换去凑分。中文轨同样写明：40% 修改率是**经验目标、无公开研究支持**，且「语体优先于修改率」——宁可停在 38%。
- **适合什么时候用**：
  - 你自己的稿子确实是人写的，被检测器误判或句式太模板化，需要一个「照着 checklist 改」的流程。
  - 想拿到**修改前后对照表**逐段审核，而不是让模型整篇重写。
- **注意事项**：
  - **这是润色工具，不是合规豁免**。多数期刊/会议要求**披露 AI 使用**；降低检测信号 ≠ 可以隐瞒。AI 起草的段落靠它改不出「人写」的出处（provenance）。
  - 帖子说「72 个 AI 高频词」：仓库实际是按**11 类模式**组织的清单（重要性膨胀、同义词轮换、机械过渡…），每类下列高危词与替换示例，不是一张 72 词平铺表。
  - 中文轨的 40% 修改率与检测器原理都属**经验对齐**，换检测器版本就可能失效；英文轨自己说「没有技能能预测 Turnitin 返回什么」。
  - 与 `humanizer-zh`（通用中文去 AI 味）的区别：这个是**学术语体专用**，带扫描脚本、protected spans 与事实审计；那个面向通用文本。
