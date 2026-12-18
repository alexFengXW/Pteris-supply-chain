# 北美 BHS 供应商寻源平台 · CIMC Pteris

面向中集天达（CIMC Pteris）北美 BHS 业务的**供应商寻源单页站**：美国供应商分布地图 + 双品类候选明细表 + RFQ 问询清单 + 判据说明。

- 纯静态，无后端、无构建步骤，**双击 `index.html` 即可查看**（数据已内联进 `*.data.js`，`file://` 下不触发 fetch 的 CORS 拦截）
- 配色取自 CIMC | Pteris 日间主题：主色波浪青 `#0b7f96`、强调黄绿 `#a8b400`、已核实青绿 `#0f9a7a`
- 每条供应商记录都指回原始来源；缺失信息写「未披露 / 待核实」，不编造
- 不设合同额口径：寻源阶段没有授标金额，不拿第三方数据库的估算值充数

## 现状（数据快照 2026-12-18）

| 指标 | 数值 |
|---|---|
| 候选供应商 | **53 家** |
| 品类 A 精密钣金加工商 | 35 家 |
| 品类 B BHS 安装承包商 | 18 家 |
| 可入短名单 | **29 家**（页面口径：非观察且已核实） |
| 已核实 | 48 家（含观察名单 23 家） |
| 待核实 | 5 家 |
| 观察名单（出局但保留） | 23 家 |
| 来源台账 | **160 条** |
| 地图点位 | 47 个（同城合并；4 家总部未公开） |
| RFQ 问询项 | 15 项（A 七问 / B 八问） |

覆盖 23 个州：TN / PA / TX / OH / WI / FL / NC 各 3–5 家，NJ / GA / IN / UT / MI / NY 各 2–3 家，
AL / NV / CO / OR / CT / MA / KS / LA / IL / MO 各 1 家；Daifuku / BEUMER / Oshkosh 总部城市未公开，
Overkill Fab（MI）官网仅披露州。

12-18 两轮合计新增的州：**MO / NC / NJ（第二家）/ WI（第三家）/ FL（第三家）/ NY（第二家）**。

**已知局限**（都写进了记录的 `todo` 字段，不在页面上美化）：

- 35 家钣金厂中，官网明写**拉丝（No.4 面）设备**的只有 EVS Metal（SL029，Timesavers 线）一家；膜厚仪型号、WPS/PQR 覆盖清单全池 0 家披露——按五项闭环严格口径，完全达标仍为 0 家，只能靠 RFQ 补证
- 18 家安装商**没有一家公开 EMR 值、OSHA 30 持证人数、bonding capacity 或州执照编号**；点名机场的项目级证据集中度：IPC Lydon 20+ 个机场、ASI 1 个（FWA CBIS），其余均无（详见 `docs/verification-2026-12-16.md`）
- `bhs_customers` 多数字段为「未披露」：美国中型厂不在官网点名客户，这一维度只能靠招标分包公示反查
- 5 家总部城市未公开（Daifuku / BEUMER / Oshkosh 全未公开；Overkill Fab / M&G Millwrights 仅披露州），进 `unlocated`，不静默丢弃

## 2026-12-18 数据合并：Cupples' J&J 两条并一条 + 官网复核

池内原有的 SL007（Cupples' J&J Company Inc.）与 SL018（Cupples' J&J Company, Inc.）是同一主体——名称只差一个逗号，早期按全名字符串去重，没认出来。本轮合并为 **SL007 一条**，并按官网重新取证：

| 项目 | 合并 / 复核后 |
|---|---|
| 主体 | Cupples' J&J Company Inc.，Jackson, TN（1063 Whitehall St, Jackson, TN 38302） |
| 厂区 | Jackson 精密钣金事业部 190,000 sq ft + Dyersburg 63,000 sq ft + Camden 分部；合计官网口径 270,000+ sq ft，约 250 人 |
| 下料 | 26 台光纤激光，最高 50kW 4525 与 30kW 6030 均带全轮廓坡口（2025-04 起投产）；碳钢/不锈钢切至 2″；台面至 120″×240″；水刀 Flow 96″×156″ 五轴 95,000 PSI 碳钢至 11″；管激光 3kW 与 12kW Bodor 带坡口（14.17″） |
| 成形 | 39 台 CNC 折弯（最高 8 轴 × 14 ft × 250 t，带前托料臂）+ 400 t 直边液压 + 2 台 330 t × 12 ft + 冲压 95/70/275 t；Davi 四辊 7/16″×72″、Faccin 双夹 5/8″×100″ |
| 焊接 | 32 台 Panasonic 机器人焊接单元（350/500 A）+ MIG/TIG/焊条/点焊/塞焊；未见 AWS D1.1 证书 |
| 机加 | CNC 镗铣、卧加（Kitamura/Mori/HAAS）、立车、走心机、线切割、Blanchard 磨；最大桥式龙门 Mitsubishi MVR-30EX 204.7″×118.1″ |
| 现场服务 | millwright、管道、电气、控制柜、吊装搬迁（自称从单机到整厂搬迁） |
| 质量 | 5 名专职 QA、5 台 CMM + 3 台 FARO 臂；ISO 9000:2008 **推进中**，无证书号 |
| 垂直度 | 官网客户门户只有 Ariba / Caterpillar / Emerson / Kubota / Motion / MTD / TOYOTA / Volvo，**无机场、航司、BHS 集成商**；产品自述含 Specialty Belt or Screw Conveyors，故垂直 2 / 工序 5，仍不入短名单 |
| 表面处理 | 官网无涂装页与涂装设备，喷塑/喷漆按「未披露」处理（判为外协或不承接） |

顺带把去重规则改严：名称归一先去掉括号注释，再把标点全部剔除（`Cupples' J&J Company Inc.` 与 `Cupples' J&J Company, Inc.` 归一为同一个 key），并且**只有同城同州才合并**——GA Cumming 的 Accufab 与 NC Raleigh 的 Accu-Fab 同名不同地，仍保留两条；重复主体的来源会并入保留那条，不随去重丢证据。当前计数：53 家（钣金 35 / 安装 18）、来源 160 条（合并时顺手删掉重复的首页来源 S229）、点位 47 个。

## 2026-12-18 交互更新：地图可拖动 + 同城多家的详情标签页

- **2026-12-18 修复（二）**：放大后拖不动——放大要重建标签（标签随缩放反向缩放），重建会换掉整个 `<svg>` 节点，而拖动/滚轮的监听绑在旧节点上。已把 SVG 绑定拆成 `bindMapSvg()`，每次 `renderMap()` 重建后重新绑定，缩放、滚轮、复位后拖动均回归验证。
- **2026-12-18 修复**：拖动改为 window 级 pointermove/pointerup 监听，**去掉 setPointerCapture**——指针捕获会把随后的 click 重定向到 `<svg>`，导致点位点击打不开详情；现点位点击、键盘回车、拖动后不误点均已回归验证。
- **地图拖动**：供应商分布地图按住即可拖动平移——1 倍（整幅可见）时也留 8% 拖动余量并有回弹，放大后可自由平移且限制在美国底图内；滚轮缩放 1–6 倍，右上角 +/−/⟲ 围绕当前视图中心缩放与复位；拖动超过 4px 不会误触发点位点击。
- **同城多家标签页**：同城 2 家及以上的点位（如杰克逊维尔：First Coast Metalworks + M&G Millwrights）点开后顶部出现标签页，逐家切换，右侧标注「同一城市 N 家」；标签会带上品类、州与观察名单状态。单家点位仍直接打开单条详情。
- **点位标签写供应商英文名**（不再写地名）：单家显示公司全名（过长按 32 字截断加省略号），同城多家按行叠放各自的英文名；鼠标悬停有原生提示，含公司名 + 城市 + 州。
- **标签不打架**：每个标签按「右 → 左 → 上 → 下」四个候选位置试摆，与已摆标签或其它点位冲突就换位；四处都放不下才隐藏（悬停/聚焦可临时显示）。1 倍时 47 个点位显示 40 个标签，放大后全部显示。
- **标签与点位随缩放反向缩放**：放大时标签与圆点保持屏幕上的固定大小，只让地理间距变大，所以放大即可读全。
- 地图底部提示更新为「拖动平移 · 滚轮缩放 · 点击点位看详情」。

## 2026-12-18 补全：M&G Millwrights 地址

M&G Millwrights, LLC 从「仅披露北佛州」落到具体地址：**836 Mamie Road, Jacksonville, FL 32205**（公司经理发布的 LinkedIn 招聘帖写明工作地点与工时 M-F 7:30–16:00，C 级来源）。
官网 mgmillusa.com 的联系页 Location 区块是地图嵌入，站点由 Cloudflare 人机验证保护，未直接读到街道地址；同址在商业名录中另有他企（Kimball Plumbing）登记，已在 `todo` 标注需直联确认。
记录层面：新增 `address` 字段并在详情卡展示；地图点位由 `unlocated` 并入 Jacksonville（与 First Coast Metalworks 同城合并）；新增来源 S269。

## 2026-12-18 订正：SD Industries 识别错误已修复

内部名单里的「SD Industries」此前误匹配到南达科他 Alexandria 的养猪设备厂（sdimfg.com，料槽/饮水/产床），主体错了。
客户给出正确官网 **sd-ind.com** 后已重写记录（SL024）：**SD Industries, LLC**，总部新泽西 Saddle Brook（250 Pehle Ave）、
制造工厂得州 Conroe（213 Porter Road）；MBE/DBE/ACDBE/SBE、AISC Certified Building Fabricator、AWS 会员，
持 Caltrans DBE、NYC SBS/SCA MBE、PANYNJ ACDBE/DBE/MBE/SBE、TxDOT SBE 与 TX HUB，CAGE 15HU7。
主业是交通/公共基础设施的建筑金属、结构钢、标识与玻璃——PANYNJ 机场特许 DBE 是机场侧邻近线索，
但暂无输送/分拣/行李直接证据，仍留观察名单（2/1）。地图点位由 Alexandria SD 改到 Saddle Brook NJ，覆盖州 24 → 23。

## 2026-12-18 第五轮：客户补全 6 家官网 → 当天入池 + 关键词库 v3.2

客户把内部初审名单里「无法唯一定位」的厂商补了官网，当天核实入池 **6 家**（品类 A 5 家 / 品类 B 1 家，「MG Millright」按拼写变体并入 M&G）：

- **The Router Mill**（Lawrenceville, GA，3/3 短名单）——3&5 轴 CNC + **Bystronic 6kW 光纤激光** + 折弯 + 装配，尺寸公差 ±0.0005″。
- **Next Level 3 LLC**（El Paso, TX，2/3 短名单）——CNC + 钣金 + 装配三线齐全，ISO 9001 在认证中，航空航天 / 数据中心。
- **M&G Millwrights**（北佛罗里达，1/3 观察）——安装 + CNC 激光切割 + 焊接 + 装配，但无点名机场 BHS 项目，留待转正条件。
- **The Long-Stanton Group**（West Chester, OH，1/3 观察）——1835 年起家的冲压 + 模具 + 机加工 job shop（与 SL001 Allen TX 同名不同主体）。
- **Overkill Fab**（密歇根，0/1 观察）——激光 + 折弯 + 焊，但产品是定制卡车中网，行业不符。
- **Seetin Design Group**（Ellenville, NY，1/3 观察）——建筑金属（楼梯栏杆 / 结构件），工艺全但行业跨度大。

只余「All Metal Fabricating (Zonk Group)」一家待补域名或城市。关键词库增补 **v3.2**（四类新词 + 三条新每日锚点 A6–A8）：`docs/keywords-expansion.md`、`docs/daily-search-anchors.md`。

## 2026-12-18 第四轮：补空白州 + 安装商换路径（详见 docs/search-log-2026-12-18.md）

本轮**新增 7 家**（品类 A 5 家 / 品类 B 2 家），其中 2 家直接进短名单：

- **EVS Metal**（Riverdale, NJ，品类 A，已核实）——官网把 Warehouse Automation 单列成页，明写 conveyor frames & supports、chutes / diverters / sortation components；
  四个美国厂区合计 27 万平方英尺，Timesavers 拉丝 + 就地喷塑，五项工序全自有。是全池唯一把「分拣与输送件」写成产品目录条目的钣金厂。
- **Automatic Systems / ASI Conveyors**（Kansas City, MO，品类 B，已核实）——turnkey BHS，官网明写「designed, installed, tested, and commissioned by our very own experts」；
  **Fort Wayne International Airport (FWA) CBIS** 项目由 Mead & Hunt 工程师具名证言，并与 Concourse Expansion 一同获 AAAE Great Lakes 年度商业项目奖。
  这是本轮唯一同时拿齐「机场点名项目 + 自有安装队」的新增安装商。

其余 5 家进待核实 / 观察名单：LMI Manufacturing（WI，垂直成立但表面处理外协且拉丝未披露）、Metal Works of High Point（NC，工序强但零行业垂直）、
Accu-Fab（NC，被 MEC 收购后叙事转向数据中心）、Reid Fabricators（NC，官网不可达）、W.L. Installers（FL，输送机安装 30 年但无机场记录）。

方法论变化：品类 B 不再优先找纯 millwright / rigging 分包商（这类几乎无机场记录），改为优先找**自带安装队伍的中小型 BHS / 输送系统厂**——ASI 与 Five Star 属同一形态，命中率最高。

## 2026-12-17 第三轮：按客户指定锚点重跑（详见 docs/search-log-2026-12-17.md 第四节）

客户指定三组每日检索锚点（`Fabrication + conveyor / sortation / baggage`、`Metal Work`、`manufacturing`），
已落成 `docs/daily-search-anchors.md`（A1–A5 + 州轮转表），当天按锚点重跑，**新增 3 家**：

- **American Conveyor Systems**（Levittown, PA，3/3）：官网自称同时服务 conveyor / material handling / metal fabrication 三个行业，
  数控转塔冲 + 12 英尺 175 吨折弯 + MIG/TIG + 喷涂房 + 控制柜 PLC，含现场安装与 BISSC 卫生级许可。
- **U.S. Metal Works**（Sandy, OR + Liberty, MS，2/2）：物料搬运与输送系统的设计、制造与完整现场安装，首次把池子推进到西海岸。
- **Metal Fab Engineering**（Winamac, IN，1/3）：激光 + 折弯 + 焊 + 粉末涂装，第三方目录写它做输送机机架/侧板/护罩，垂直待证。

锚点效果：`Fabrication + conveyor` 与 `Metal Work + material handling` 值得每日跑；`Fabrication + sortation` 目前只出同行，降为每周。

## 2026-12-17 内部初审名单入库（详见 docs/intake-2026-12-17.md）

客户提供 17 家内部初审通过厂商，逐家回官网核实后：**新增 7 家、已在池 2 家、暂不入池 8 家**。

- 新增：Cupples' J&J（TN，27 万平方英尺 + millwright 现场队）、AmeriTex（TX，20kW/1.5″ 厚板）、PTR Group（PA）、
  Celtic Manufacturing（FL，ISO 9001 + AWS CWF）、Stout Conveyors（CO，观察）、SD Industries（SD，观察）、First Coast Metalworks（FL）。
- 已在池：W. M. Kelley（SL004）、VALCO（SL005）。
- 暂不入池的 8 家（SDG / All Metal Fabricating (Zonk Group) / Overkill / M&G Millwrights / MG Millright / The Router Mill /
  N3xt Level / Longstanton）属「同名主体多、无法唯一定位」；12-18 客户补全官网后其中 7 家已入池（见上「第五轮」），
  只余 **All Metal Fabricating (Zonk Group)** 待补域名或城市。

关键词库同步升级到 v3（四层结构 + 六条检索式模板）：`docs/keywords-expansion.md`。

## 2026-12-17 增补（详见 docs/search-log-2026-12-17.md）

- **Equipment Erectors, Inc. (EEI)** · Somerset, NJ · 品类 B · 已核实进短名单：BHS「spec manufacturer」+ 全美现场安装，客户写机场当局与航空公司。
- **Darana Hybrid, Inc.** · Hamilton, OH · 品类 B · 观察名单：全美 50 州持照的输送机安装分包，有航空货运枢纽经验，但无 BHS 项目证据。
- 品类 A 本轮零新增：通用关键词只能搜到名录页与中国外贸厂，下一步改走 BHS OEM 供应商名录与机场招标分包公示。
- 待核队列：CAGE（TX，咨询/CM 角色不符）、JSM & Associates（BHS 设计）、Millwrights & Machinery Erectors（FL，仅名录级证据）。

## 核实进展（2026-12-16）

原 17 条「待核实」已全部核实完毕，逐条判定与原文摘句见 [`docs/verification-2026-12-16.md`](docs/verification-2026-12-16.md)。要点：

- **新增 4 家进短名单**：IPC Lydon（点名 20+ 机场，含 BOS/JFK/LGA/ATL/LAS/SEA/PDX/HNL）、Diversified Conveyors（交钥匙 BHS + TSA 在线安检 + 50 州执照）、CT Conveyor（2015 年起专营 BHS 安装）、WyCo Services（麦卡伦首个 RFID 在线行李系统 + SLC 现场）
- **13 家核实后进观察名单**：品类 A 的 8 家全部没有 BHS/分拣垂直证据；品类 B 的 5 家分别因竞合（G&S、Daifuku）、角色不符（Oshkosh 是运维总包）、无机场证据（NKC、CSI）出局，每条都写了复活条件
- **顺带修掉一个分数标度 bug**：`merge_raw.py` 一直把安装商侧的 0–5 分当成 0–10 分再除以 2，导致所有品类 B 记录的分数被腰斩（IPC Lydon 的 5/4 显示成 2/2、Five Star 的 5/4 显示成 2/2）。已改为两品类统一 0–5 标度，并按品类区分弹窗里的维度标签（A：垂直度/工序；B：live airport/BHS 实绩）
- **列表排序改为短名单优先**：同组内再按两道门槛总分排序，避免 5/5 分的竞合方（Daifuku）压在所有候选之前
- **口径变更**：「已核实」不再等于「拿到项目级供方证据」，而是「判定该条能否过门槛的关键项都有来源支撑」——结论可能是过，也可能是不通过；页面与台账同步改为「可入短名单 / 观察名单」两个可操作状态

## 平台架构

```
采集  ──►  data/*.json  ──merge_raw.py──►  intel.json  ──to_sql.py──►  SQLite（db/sourcing.sqlite3）
                                                              │
                                                              ├──from_sql.py──►  intel.json / supplier-map.json
                                                              │                        │
                                                              │                  build_offline.py ──► 离线包 / GitHub Pages
                                                              └──build_map.py（点位按总部城市重算）
```

**三条铁律**：

1. **SQL 是唯一事实来源**——供应商、来源台账、地图点位、RFQ 都在库里，`intel.json` 与 `supplier-map.json` 是导出物，不要手改（会被下次导出覆盖）
2. **站点只读导出物**——静态站不连库，所以离线包、GitHub Pages 都能跑
3. **凭据不进仓库**——GitHub token 只记路径，`.gitignore` 排除 `db/*.sqlite3` 与 `build/`

### 数据层（5 张表）

| 表 | 内容 | 关键字段 |
|---|---|---|
| `meta` | 数据截止日、口径、版本 | `asof` / `method` / `version` |
| `supplier_links` | 供应商候选（双品类共用） | `vendor_category` / `capability_json` / `score_vertical` / `score_process` / `evidence_level` / `watchlist` |
| `sources` | 来源台账 | `url` / `grade`（S/A/B/C）/ `access_status` |
| `map_points` | 美国地图点位 | `x`/`y`（viewBox `0 0 1000 626`）、`lat`/`lon` |
| `rfq_items` | RFQ 问询清单 | `vendor_category` / `seq` / `question` |

建表语句见 [`db/schema.sql`](db/schema.sql)，字段口径见 [`docs/data-schema.md`](docs/data-schema.md)。

### 双品类字段

`vendor_category` 只有两个取值，`capability_json` 按品类填不同属性：

```jsonc
// 品类 A：钣金加工商
{"laser_max_carbon_mm":25,"laser_max_ss_mm":null,"laser_power_kw":8,"press_tonnage":200,
 "press_bed_ft":12,"welding":["MIG","TIG","robotic"],"brushing":"未披露","powder_coating":"inhouse",
 "film_thickness_gauge":null,
 "processes":{"laser":"inhouse","bending":"inhouse","welding":"inhouse","brushing":"未披露","coating":"inhouse"}}

// 品类 B：安装承包商
{"service_area":["GA","TN","AL"],"airport_projects":[{"airport":"ATL","year":2023,
 "scope":"BHS conveyor installation","amount":"未披露"}],"bhs_projects":3,"live_airport":true,
 "osha30_count":null,"emr":null,"union_status":"union","licenses":null,
 "bonding_capacity_usd":null,"night_work":true}
```

## 单文件版（最省事的看效果方式）

```bash
python scripts/build_single.py            # 生成 北美BHS供应商寻源平台.html
```

产出**一个 297KB 的 HTML 文件**：CSS、JS、数据、logo 全部内联，双击就打开，不需要起服务、不依赖任何外部文件，断网可用，也可以直接发微信/邮件给同事。仓库根目录的 `北美BHS供应商寻源平台.html` 就是它的产物（改数据后重跑一次脚本即可刷新）。

与多文件版的关系：多文件版（`index.html` + `app.js` + `intel.json`）适合部署到 GitHub Pages、便于分块维护；单文件版适合分发和存档。两者共用同一份 `intel.json` / `supplier-map.json`，数据不会不一致。

## 本地预览

```bash
# 方式一（推荐）：双击 index.html（数据已内联，file:// 可用）
# 方式二：起本地服务
python -m http.server 8080
```

## 数据更新

**先改库，再导出**：

```bash
# 0) 采集件 → 归一化（幂等）
python scripts/merge_raw.py

# 1) 按总部城市重算地图点位（同城合并）
python scripts/build_map.py

# 2) 建库 / 写库后从库导出
python scripts/to_sql.py
python scripts/from_sql.py && python scripts/from_sql.py --check   # exit 0 = 库与导出物一致

# 3) 打包离线版（JSON 内联成 <script> 全局变量）
python scripts/build_offline.py --dir . --name 北美BHS供应商寻源

# 4) 自检：占位符 + 节点渲染 + 来源引用自洽
python scripts/verify_site.py --dir build/offline
```

`verify_site.py` 返回 `"ok": true` 才算过；`from_sql.py --check` 返回 0 表示库与导出物一致。

## 目录

```
index.html            单页
app.js                渲染逻辑（地图 / 筛选 / 表格 / 详情弹窗 / 导出）
styles.css            样式（CIMC Pteris 日间主题，改色只改 :root）
intel.json            ★ 站点数据（由库导出）
supplier-map.json     美国地图点位（预投影 SVG）
assets/               logo、favicon
data/                 采集件（fabricators.json / installers.json，保留溯源）
scripts/              merge_raw / to_sql / from_sql / build_map / build_offline / verify_site
db/                   schema.sql、us-states.json（48 州州界路径）；*.sqlite3 不入库
docs/                 字段定义、采集规则、判据、交接说明
build/offline/        离线包产物（不入库）
```

## 部署

推送到 `main` 后，仓库 Settings → Pages 选 `main` 分支根目录即可发布；纯静态站点无需构建。

## 口径边界

- 本表收录的是**「谁有能力做」**，不是「谁已经在做」：关系证据（是否给某集成商供过货）只作加分，不作准入
- 证书只作加分：美国中型 job shop 普遍没有 ISO，拿证书当硬门槛会误杀
- 证据分级：S=合同/招标公示原文，A=企业官网自述页，B=第三方目录，C=仅名录提及；**C 级只作线索，不作结论**
- 第三方数据库的员工数、营收一律标「待核实」，不与官网原文混用


## 专员跟进与 RFQ 自定义（2026-12-17）

平台从「只能看」变成「可以推着走」，两处交互都写在前端，不需要后端：

**1. 跟进台账（`#track`）**
- 供应商详情弹窗底部新增「专员操作」，点「开始跟进」后该条转入跟进台账，保留名称与品类。
- 九个维度：当前状态（S0 待初筛 / S1 待验证 / S2 验证中 / S3 已审厂 / S4 已准入 / S5 试单中 / S6 合格供方 / H 暂缓 / R 淘汰）、状态更新日、已具备证据、进下一状态的缺口、下一步动作、报价可采信度、负责人、目标日、备注。
- 除「当前状态」是下拉，其余均为自由填写；**任一字段改动都会把「状态更新日」写成当天**（本地时区）。
- 表格横向滚动时「供应商」列钉住，避免滚到右侧丢失行对应关系。

**2. RFQ 问询清单（`#rfq`）**
- 每个节点的问题、为什么问、期望三段都可直接编辑；可无限「＋ 添加节点」，可「×」删除单条，可按品类恢复默认清单。

**3. 两个清单位联动**
- 供应商转入跟进台账后，**从供应链清单里消失**（清单计数会写「不在清单：跟进台账 N 家」）。
- 在跟进台账里「移出」该行，供应商**自动回到供应链清单**；移出后 10 秒内可「撤回」把行和已填内容一起恢复。
- 供应链清单行尾新增 `×` 删除：先弹确认框，确认后从清单移除，底部出现撤回条（10 秒）。删除只影响清单显示，不改动 `intel.json` 里的记录本身。

**4. 地图点位跟着清单走**
- 地图点位从「供应链清单里仍在的供应商」生成：某家在清单里被删除，对应点位同步消失。
- 同城多点位（如孟菲斯 2 家）删掉其中一家，标注会从「· 2 家」变成单家；该城最后一家被删，点位整体移除。
- 地图底部会写「已从清单删除 N 家，数据点已同步移除」，避免看图和看表对不上却找不到原因。
- 注意：转入跟进台账的供应商**仍在地图上**（它只是从清单挪到台账，没被删除）。

**5. 跟进台账导出 Excel**
- 台账右上「导出 Excel」直接生成真正的 `.xlsx`（前端用 CRC32 + ZIP store + OOXML 手写，不引外部库、不联网），列宽已设好，中文不乱码。

**存储与限制**：三处状态都写在浏览器 `localStorage`（键 `pteris.track.v1` / `pteris.rfq.v1` / `pteris.deleted.v1`），换机器、换浏览器或清缓存不会同步，也不会回写 `intel.json`。隐私模式下 `localStorage` 被禁时页面会给出红字提示，此时改动只在本页有效。多文件版与单文件版是两个不同来源（http/https 与 file://），本地记录互不相通。
