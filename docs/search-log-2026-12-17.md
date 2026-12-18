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

---

## 五、客户澄清 7 家后的再入库（同日晚）

客户把 8 家「无法唯一定位」的名称澄清了 7 家（MG Millright 经确认即 M&G Millwrights，Long stanton 即 Long-Stanton）。
按澄清后的官网逐一核实，**6 家进池（其中 2 家观察名单）、1 家（All Metal Fabricating / Zonk Group）仍待澄清**。
（注：本轮记录编号在与同日「第四轮」合并后统一为 SL034–SL038 / SL118、来源 S259–S266，下表已按合并后编号登记。）

### 5.1 进池（6 家）

| 编号 | 公司 | 城市 | 判定 | 分数 | 关键证据 |
|---|---|---|---|---|---|
| SL034 | The Router Mill | Lawrenceville, GA | 短名单 | 3 / 3 | 3&5 轴 CNC 路由（Onsrud 60×144 / 72×144、Mazak）、Bystronic 6kW 光纤激光、折弯装配；线上下单 nestcutbend |
| SL035 | The Long-Stanton Group | West Chester, OH | 观察名单 | 1 / 3 | 六代家族冲压-钣金 job shop：连续模/传递模冲压、折弯、MIG/TIG、点焊、铆接、热处理、粉末涂装、模具自制、看板供货 |
| SL036 | Next Level 3 LLC | El Paso, TX | 短名单 | 2 / 3 | CNC 机加 + 钣金 + 合同制造（装配、BOM 成本透明、供应商管理库存）；ISO 9001 认证进行中 |
| SL038 | Seetin Design Group Inc. | Ellenville, NY | 观察名单 | 1 / 2 | 建筑金属（楼梯/栏杆/结构与装饰金属件），图纸深化+自有车间制造 |
| SL118 | M&G Millwrights, LLC | 北佛罗里达（城市未披露） | 观察名单 | 1 / 3 | millwright 安装维护 + 自有 CNC 激光切割/设计/焊接加工 |
| SL037 | Overkill Fab | 密歇根（城市未披露） | 观察名单 | 0 / 1 | 皮卡格栅/保险杠改装/车标，消费改装市场，行业不符 |

**注意点（都写进了记录）**

- Long-Stanton 官网被 Cloudflare 403 拦截，能力词取自第三方档案（Prospeo）与合作方案例（VertiGrille）：冲压件是 0.025″ 不锈钢走连续模、滚磨去毛刺；建厂年份 1835 与「内战时期起家」两说并存，已列入 todo。
- The Router Mill 的主场是**塑料与铝板**（公差 .0005″、真空装夹），钢件能力未明，做 BHS 结构件前必须先问材料范围。
- Next Level 3 的 ISO 9001 是「In Progress」，不算持证，不写进 certs 正面口径。
- Seetin 是建筑金属（楼梯栏杆），垂直度只有 1 分；价值在深化设计（shop drawings）能力。
- Overkill Fab 与 M&G Millwrights 城市未披露，进 unlocated，地图上不显示。

### 5.2 仍待澄清（1 家）

- **All Metal Fabricating (Zonk Group)**：与池内 SL001「All Metals Fabricating, Inc.」（Allen, TX）疑为同一家或其关联方，zonk.com 为电子元件代理。请给官网域名或所在城市，当天可判。

### 5.3 词库扩到 v3.2

按这 7 家的业务关键词补了 4 个词族（冲压与模具、二次工序与供货模式、路由加工与线上下单、millwright 复合词、合同制造词），并新增每日锚点 A6–A8。详见 `docs/keywords-expansion.md` 第九节。

### 5.4 池子变化

- 品类 A：26 → **31 家**；品类 B：15 → **16 家**；合计 41 → **47 家**（本节口径；与同日「第四轮」7 家合并去重后全池 **54 家 = 36 A + 18 B**）
- 来源：134 → **142 条**；合并后全池 **154 条**；点位：36 → **40 个**（新增 Lawrenceville GA、West Chester OH、El Paso TX、Ellenville NY），合并后全池 **47 个**；未定位 5 家
- 覆盖州：21 → **22 个**（新增 NY；GA 此前已覆盖），合并后全池 **24 州**；观察名单 17 → **19 家**，合并后全池 **23 家**（短名单 31 家）


---

## 七、订正记录（2026-12-18）：SD Industries 识别错误

客户指出 SL024「SD Industries」主体定位错误。核查确认：此前入库的是南达科他 Alexandria 的养猪设备厂
（sdimfg.com，料槽/饮水/产床），与客户名单里的公司不是同一家。按客户给出的官网 **sd-ind.com** 重写记录：

- **正确主体**：SD Industries, LLC——总部 250 Pehle Ave, Ste 200, Saddle Brook, NJ 07663；制造工厂 213 Porter Road, Conroe, TX 77301（官网 /contact 页）。
- **业务**：建筑金属、结构钢、杂项金属、标识与玻璃定制制造，服务交通（含铁路）、政府、商业与机构项目。
- **资质**（官网）：AISC Certified Building Fabricator、AWS 会员、MBE/DBE/ACDBE/SBE；Caltrans DBE、NYC SBS/SCA MBE、PANYNJ ACDBE/DBE/MBE/SBE、TxDOT SBE、TX HUB；CAGE 15HU7。
- **判定**：垂直分 2（PANYNJ 机场特许 DBE、铁路/交通项目为邻近线索，但无输送/分拣/行李直接证据），工艺分 1（设备清单未公开），**观察名单不变**。
- **来源**：S238 重写为 sd-ind.com 首页（原 sdimfg.com 指向作废）；新增 S267（/contact）、S268（Procore 档案，C 级，含 bonding $15M/$30M 待核）。
- **影响**：地图点位 Alexandria SD → Saddle Brook NJ；覆盖州 24 → 23（SD 退出，NJ 增至 3 家）；来源 154 → 156。

教训：内部名单只给公司名时，同名主体必须用官网或城市闭环才能入库；本次错误正是名字歧义导致的误匹配，与 §6 规则一致。

## §8 2026-12-18 去重合并：Cupples' J&J（SL018 → SL007）

本轮不用新检索，只做入库卫生与官网复核。

- **问题**：SL007「Cupples' J&J Company Inc.」与 SL018「Cupples' J&J Company, Inc.」是同一主体（cupplesjandj.com），
  `merge_raw.py` 当时按全名字符串去重，逗号差异导致漏判，两条各自建号、各自打分（2/5 与 2/3）。
- **处理**：合并为 SL007 一条，SL018 作废；两条的来源（S036–S041、S229）与新增的 4 条官网页（S270–S273）合并到一条记录。
- **官网复核（2026-12-18 实测 200）新增/校正的事实**：
  - 三处厂区：Jackson 精密钣金事业部 190,000 sq ft、Dyersburg 63,000 sq ft、Camden 分部（官网合计口径 270,000+ sq ft）。
  - 26 台光纤激光，最高 50kW 4525 与 30kW 6030 均带全轮廓坡口，2025 年 4 月起投产；碳钢/不锈钢切至 2″、台面 120″×240″。
  - 水刀 Flow 96″×156″ 五轴 95,000 PSI，碳钢至 11″；管激光 3kW 与 12kW Bodor（14.17″，带坡口）。
  - 39 台 CNC 折弯（最高 8 轴 × 14 ft × 250 t）+ 400 t 直边液压 + 2 台 330 t × 12 ft + 冲压 95/70/275 t。
  - 32 台 Panasonic 机器人焊接单元（350/500 A）；质量 5 人、5 台 CMM + 3 台 FARO；ISO 9000:2008 仍为「推进中」。
  - 客户门户只有 Ariba / Caterpillar / Emerson / Kubota / Motion / MTD / TOYOTA / Volvo —— 无机场、航司或 BHS 集成商。
  - 官网无涂装页与涂装设备，喷塑/喷漆维持「未披露」。
- **判定**：垂直 2 / 工序 5，仍不入短名单（垂直证据只到通用物料搬运与工业 OEM）。
- **去重规则改严**：名称先剥括号注释、再剔全部标点做 key，且**必须同城同州才合并**；
  同名的 GA Cumming「Accufab」与 NC Raleigh「Accu-Fab」因此不被误并。
- **计数**：全池 54 → **53 家**（钣金 36 → 35，安装 18 不变）；来源 157 → **160 条**（合并时删掉重复首页来源 S229）；点位 47 个不变（Jackson 由 2 家合并为 1 家）。
