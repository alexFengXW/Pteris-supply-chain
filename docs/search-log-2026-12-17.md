# 检索日志 · 2026-12-17

本轮目标：给候选池补盲区。已有 29 家集中在 TX / GA / IN / OH / UT / TN / WI / AL / MI / PA / NV / CT / MA / LA / IL / KS，
**东北走廊（NJ/NY）、五大湖腹地、西海岸与东南沿海都没有覆盖**。

## 一、进池（2 家，均为品类 B 安装承包商）

| 编号 | 公司 | 城市 | 判定 | 分数 |
|---|---|---|---|---|
| SL114 | Equipment Erectors, Inc. (EEI) | Somerset, NJ | 已核实 · 短名单 | 2 / 3 |
| SL115 | Darana Hybrid, Inc. | Hamilton, OH | 已核实 · 观察名单 | 1 / 1 |

**为什么是这两家**

- EEI：官网把自己写成 Baggage Handling Systems 的「spec manufacturer」，Somerset 自有制造厂可自制辊筒/结构件/输送设备，
  再全美范围现场安装；客户写「Airlines, Airport Authorities, and the world's largest parcel delivery companies」。
  制造 + 安装一体，正好补新泽西这个空白州。缺的是点名机场，所以 live airport 只给 2 分。
- Darana Hybrid：全美 50 州持照的电控-机械分包商，给输送机厂商做安装，客户含 Amazon Air Hub（CVG 航空货运枢纽）。
  有航空货运侧窗口作业经验，但整站检索不到 airport baggage / BHS 字样，按 B 类门槛只能进观察名单，
  复活条件写死为「拿到任一机场 BHS 分包合同或点名机场行李项目」。

## 二、进待核队列（未入池，明日继续）

| 公司 | 城市 | 为什么不入池 |
|---|---|---|
| CAGE, Inc. | Irving, TX | 做 BHS 规划/设计/施工管理/调试，累计参与 20 亿美元行李系统项目，但角色是咨询与 CM，不是施工安装。与 Oshkosh 同类问题。官网 cage-inc.com 本轮抓取失败（0 字节），需换浏览器复核。 |
| JSM & Associates | 未披露 | BHS 设计事务所，案例含 MCO / MIA / SJU / CVG / CLT，同样是设计方不是安装方。 |
| Millwrights & Machinery Erectors | Tampa, FL | Blue Book 名录显示其 CSI 码覆盖 34 77 16 行李输送设备，但只到名录级证据（C 级），无官网能力页，暂不入池。 |

## 三、品类 A 结论：通用关键词已经失效

对钣金侧跑了三组检索（precision sheet metal + conveyor / sortation / baggage；服务输送分拣行业的 fab shop；各州 precision sheet metal 名录），
命中结果 90% 是：Thomasnet 名录页、中国外贸加工厂（深圳/苏州/宁波）、以及完全无关的通用机加工厂。
**没有一家新厂能拿出 BHS / 分拣垂直证据。** 继续用这些词只会往池子里灌 0 分记录。

下一轮 A 类要换路径（已记入方法结论）：
1. BHS OEM（Daifuku / Vanderlande / BEUMER / G&S / Five Star）的**公开供应商名录与分包公示**；
2. 机场改扩建项目的**分包商名单**（PANYNJ、LAWA、DFW、ORD 的 bid tabulation）；
3. 行业协会会员名录（IABSC、MHEDA）逐家反查官网行业页。

## 四、数据变更

- 供应商 29 → 31 家（A 16 / B 15）
- 短名单 15 → 16 家；观察名单 14 → 15 家；待核实仍为 0
- 来源台账 122 → 126 条
- 地图点位 25 → 27 个（新增 Somerset NJ、Hamilton OH）
- 覆盖州 16 → 17（新增 NJ）

---

## 四、按客户指定锚点重跑（同日第三轮）

客户反馈「关键词范围偏窄」，指定加入三组每日锚点：**Fabrication + conveyor / sortation / baggage**、**Metal Work**、**manufacturing**。
锚点已落成 `docs/daily-search-anchors.md`（A1–A5，含检索式与州轮转表），本节是当天按锚点重跑的记录。

### 4.1 进池（3 家，品类 A）

| 编号 | 公司 | 城市 | 判定 | 分数 | 命中锚点 |
|---|---|---|---|---|---|
| SL026 | American Conveyor Systems | Levittown, PA | 已核实 · 短名单 | 3 / 3 | A1 / A4 |
| SL027 | U.S. Metal Works | Sandy, OR（+ Liberty, MS） | 已核实 · 短名单 | 2 / 2 | A4 / A5 |
| SL028 | Metal Fab Engineering | Winamac, IN | 已核实 · 短名单 | 1 / 3 | A1 |

- **American Conveyor Systems**：官网原话 "serving the conveyor, material handling, and metal fabrication industries since 1983"——三个行业一次占全。
  能力页给了完整设备清单（Muratec/Weidemann 数控转塔冲、AccurPress 6'-76T 与 12'-175T 折弯、MIG/TIG、Timesavers 36" 砂光、OSHA 喷涂房、装配区），
  另有控制柜与 PLC、现场安装，以及 BISSC 卫生级制造许可。属于「整机 + 供件 + 安装」三合一的厂，是本轮质量最高的一家。
- **U.S. Metal Works**：俄勒冈 Sandy 与密西西比 Liberty 两厂，「design, fabrication and complete field installation」，
  产品含气力/机械输送机、输送部件、除尘、压力容器、工艺撬装。首次把池子推进到**西海岸**（OR）。能力页没给设备参数，故工序给 2。
- **Metal Fab Engineering**：1960 年前后建厂，激光 + 数控折弯 + 焊接 + 粉末涂装，OEM 单一窗口。**
  垂直只到目录级**（Thomasnet 写它做输送机机架/侧板/支腿/护罩/耐磨件），官网首页没有 conveyor 字样，按规则垂直分给 1，todo 里写死「拿具名输送客户才能抬到 3」。

### 4.2 未进池但值得记的（待核队列新增）

| 公司 | 城市 | 情况 |
|---|---|---|
| Millard Manufacturing | La Vista, NE | 不锈钢食品加工设备（卫生级输送、灌装），设计+制造+安装一体，40 余年；但垂直是食品，不是 BHS，且 NE 属新州——待判是否按「相近行业」收录 |
| Central Ohio Fabricators | Mount Vernon, OH | 物料搬运货架/料架 35 年，SolidWorks 设计 + 打样；无输送/分拣/行李证据，官网仅首页可读 |
| HERR Industrial | Lititz, PA | 输送机与涂装线整机厂，含工程/制造/安装，50–99 人；属整机厂非代工厂，与「供应商」口径不同 |
| Dickmann Manufacturing | Grafton, WI | 7 万平方英尺、约 50 人、ISO 9001:2015、PPAP、CMM；通用钣金冲压，无行业垂直证据 |
| Industrial Fabrication Co. | Sultan, WA | Thomasnet 条目：定制输送机（皮带/链式/螺旋），10–49 人；官网未定位到，仅目录级 |
| Austin Mac | Seattle, WA | 1929 年，纸浆/化工/砂石输送机；行业垂直不符（散料而非包裹/行李） |

### 4.3 锚点效果

| 锚点 | 命中质量 | 说明 |
|---|---|---|
| `"fabrication" "conveyor"` | **高** | 捞出 American Conveyor Systems、Metal Fab Engineering；前者是本周最好的一家 |
| `"metal work" ("material handling" OR baggage)` | **中高** | 捞出 U.S. Metal Works；这个词能命中不投 SEO 的老厂，但噪声也大（装修金属件公司多） |
| `"fabrication" "sortation"` | 低 | 结果几乎全是 OEM 与集成商（Honeywell、Fives、Vanderlande），没有加工厂 |
| `"manufacturing" "baggage handling"` | 中 | 命中 G&T、Five Star、G&S 等 BHS 整机厂（Five Star 已在池），但都是同行不是供应商 |
| `"metal work" + airport` | 低 | 命中机场航站楼的建筑金属件（扶手、幕墙）承包商，与 BHS 无关 |

**结论**：`Fabrication + conveyor` 和 `Metal Work + material handling` 两组值得每天跑；
`Fabrication + sortation` 暂时只出同行，改为每周一次；`baggage` 类词仍然只有整机厂与安装商，加工厂侧要回到「给 OEM 做件的厂」这条线。

### 4.4 池子变化

- 品类 A：23 → **26 家**；总计 38 → **41 家**
- 来源：127 → **134 条**
- 点位：33 → **36 个**（新增 Levittown PA、Sandy OR、Winamac IN）
- 覆盖州：20 → **21 个**（新增 OR）
- 短名单：21 → **24 家**；观察名单仍 17 家
