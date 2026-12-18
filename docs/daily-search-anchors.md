# 每日检索锚点（2026-12-17 起执行）

用途：把「想到什么搜什么」变成固定动作。每天至少跑一遍下表锚点，录命中，周末复盘命中率。
（完整词库见 `docs/keywords-expansion.md`；本文件只管**每天必跑的那几组**。）

## 一、锚点表

| 编号 | 锚点 | 检索式（原样可粘） | 想找什么 | 频率 |
|---|---|---|---|---|
| A1 | **Fabrication + conveyor** | `"fabrication" "conveyor" ("metal" OR "sheet metal") <state>` | 给输送机做件的加工厂 | 每工作日 |
| A2 | **Fabrication + sortation** | `"fabrication" "sortation" (conveyor OR "sorter") <state>` | 分拣系统配套件 | 每工作日 |
| A3 | **Fabrication + baggage** | `"fabrication" OR "manufacturing" "baggage handling" (conveyor OR carousel) <state>` | 行李系统侧的直接供应商 | 每工作日 |
| A4 | **Metal Work** | `"metal work" (conveyor OR "material handling" OR "baggage") <state>` | 用「metal work」自称的厂（美国中小厂常用这个词，比 fabricator 覆盖更广） | 每工作日 |
| A5 | **manufacturing** | `"manufacturing" ("conveyor" OR "sortation") company (<state> OR USA)` | 自称 manufacturing company 而非 fabricator 的主体 | 每工作日 |
| B1 | 安装侧（既有） | `("conveyor installation" OR millwright) ("airport" OR baggage) <state>` | 品类 B 承包商 | 每周一 |
| A6 | **stamping / job shop** | `("metal stamping" OR "progressive die" OR "job shop") ("conveyor" OR "sortation" OR stainless) <state>` | 冲压-钣金 job shop（Long-Stanton 类） | 每工作日 |
| A7 | **millwright + 加工** | `millwright ("custom fabrication" OR "CNC laser" OR welding) <state>` | 安装+自制复合厂（Cupples、M&G 类） | 每工作日 |
| A8 | **线上接单厂** | `("upload" OR "instant quote") ("laser" OR "press brake") fabrication <state>` | 线上下单+实体车间（Router Mill 类） | 每周三 |
| B1 | 安装侧（既有） | `("conveyor installation" OR millwright) ("airport" OR baggage) <state>` | 品类 B 承包商 | 每周一 |
| B2 | 反向验证 | `site:<domain> ("conveyor" OR "sortation" OR "baggage")` | 已入池记录的垂直证据复核 | 每周 |

`<state>` 按州轮转：一周覆盖 10 州，两周覆盖全池 21 州 + 空白州（NY / WA / CA / NC / SC / MS / NE / MO / AZ / MD）。

## 二、为什么加这些锚点（2026-12-17 的实证）

- 原库只有 `sheet metal fabricator` / `precision sheet metal` 一类**角色词**，命中的多是「什么都能做、什么行业都不精」的通用加工厂。
- 用户给的三个锚点全是**更宽、更口语的词**：`Fabrication`（比 fabricator 覆盖更多动词用法）、`Metal Work`（美国中小厂首页原话）、
  `manufacturing`（比 fabricator 高的层，常出现在自称 manufacturer 的输送设备厂）。
- 实测：`"fabrication" "conveyor"` 与 `"metal work" "material handling"` 两组当天就捞出 3 家官网能对上的厂
  （American Conveyor Systems、U.S. Metal Works、Metal Fab Engineering），其中前两家是「既做设备又做件」的类型，
  比只做钣金的厂更容易转化。

## 三、锚点组合规则

1. **必须带行业词**（conveyor / sortation / baggage / material handling）——只搜 `Fabrication` 会全是目录页。
2. **必须带地域**——美国加工厂 90% 是区域性的，带州名命中率提升明显。
3. 一次检索式里不要超过 4 个词组，超过就退化成目录页结果。
4. 命中后先看官网首页有没有行业词；首页没有、只有第三方目录提到的，垂直分按 1 记，并在 todo 里写明「垂直待证」。

## 四、当天必须做的三件事

1. 新命中的公司：官网能打开 → 抓能力页 → 入池或入待核队列；
2. 官网打不开的：记进 `docs/search-log-<date>.md` 的待核队列，写清卡在哪；
3. 每组锚点记一条「命中 / 无效」，攒够两周做一次词效复盘。
