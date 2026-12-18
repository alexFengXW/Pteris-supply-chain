# 关键词库 v3.1（2026-12-17 按内部初审名单扩展 + 客户指定锚点）

> **每日必跑的锚点在 `docs/daily-search-anchors.md`**（A1 Fabrication+conveyor / A2 Fabrication+sortation /
> A3 Fabrication+baggage / A4 Metal Work / A5 manufacturing）。本文件是完整词库，锚点是其最小执行集。


来源：对 17 家内部初审厂商的官网能力页做词频归纳，把「他们怎么描述自己」变成「我们怎么搜别人」。
用法：每条检索式 = **角色词 × 能力词 × 垂直词 × 地域/资质词**，四段至少各取一个。

## 一、角色词（决定这家厂是干嘛的）

- 加工侧：`contract manufacturer` / `job shop` / `custom fabricator` / `precision sheet metal fabricator` / `metal fabrication company` / `build-to-print`
- 设备侧：`conveyor manufacturer` / `sortation system manufacturer` / `material handling equipment manufacturer` / `OEM`
- 安装侧：`conveyor installation contractor` / `millwright` / `rigging contractor` / `machinery mover` / `field services` / `mechanical contractor`
- 混合：`design-build fabricator` / `turnkey material handling` / `fabricate and install`

## 二、能力词（决定能不能做 BHS 的件）

**下料**
`fiber laser`（10kW / 20kW / 50kW）/ `tube laser` / `waterjet` / `high-definition plasma` / `CNC punch` / `turret punch` / `shearing`

**成形**
`CNC press brake` / `panel bender` / `plate rolling` / `four-roll forming` / `stamping` / `deep draw` / `tube bending`

**连接**
`MIG` / `TIG` / `robotic welding` / `spot welding` / `stud welding` / `AWS D1.1` / `AWS CWF` / `certified welders`

**机加**
`CNC machining` / `boring mill` / `horizontal machining` / `vertical turning` / `Swiss turning` / `wire EDM` / `Blanchard grinding`

**表面**
`powder coating` / `wet paint` / `anodizing` / `galvanizing` / `zinc plating` / `brushing` / `graining` / `passivation`

**装配与工程**
`hardware insertion` / `assembly` / `subassembly` / `design for manufacturability` / `DFM` / `reverse engineering` / `CAD/CAM`

## 三、垂直词（决定是不是这个行业，硬门槛）

- 机场：`baggage handling system` / `BHS` / `baggage conveyor` / `carousel` / `tilt tray sorter` / `early bag storage` / `TSA screening` / `in-line screening`
- 分拣与输送：`sortation` / `sorter` / `conveyor systems` / `accumulation conveyor` / `overhead conveyor` / `telescoping conveyor` / `merging` / `induction`
- 场景：`parcel and delivery` / `package handling` / `postal sorting` / `distribution center` / `fulfillment` / `air cargo` / `warehouse automation`
- 相近可转化：`material handling` / `automated storage and retrieval` / `ASRS`

## 四、规模与资质词（决定能不能扛项目）

- 规模：`sq ft facility` / `square feet manufacturing` / `employees` / `multi-site` / `second shift` / `24/7`
- 资质：`ISO 9001:2015` / `AS9100` / `AWS D1.1` / `AWS CWF` / `CAGE code` / `ITAR` / `UL listed` / `IATF 16949`
- 承包与合规：`EMR` / `OSHA 30` / `bonding capacity` / `prevailing wage` / `DBE` / `MBE` / `SBE` / `union` / `non-union` / `badge access`

## 五、检索式模板（可直接粘）

```
# 品类 A：找能供 BHS 结构件/钣金件的厂
("baggage handling" OR "sortation" OR "conveyor") "sheet metal" fabricator ("ISO 9001" OR "AWS") <state>

# 品类 A：找厚板/大件能力（转盘、机架）
"fiber laser" ("20kW" OR "50kW") "press brake" fabricator ("conveyor" OR "material handling") <state>

# 品类 A：找既做设备又做件的（最容易转化）
("conveyor manufacturer" OR "material handling equipment") ("custom fabrication" OR "contract manufacturing") <state>

# 品类 B：找能进机场施工的分包
("conveyor installation" OR "millwright") ("airport" OR "baggage") ("night" OR "phased" OR "badge") <state>

# 品类 B：找 millwright 带加工能力的（供件+安装一体）
millwright ("fabrication" OR "machine shop") ("conveyor" OR "sortation") <state>

# 反向验证：确认真在干这行
site:<domain> ("baggage" OR "sortation" OR "conveyor")
```

## 六、本轮新增的词（原库里没有的）

`build-to-print`、`four-roll forming`、`Blanchard grinding`、`hardware insertion`、`CAGE code`、`AWS CWF`、
`telescoping conveyor`、`overhead conveyor`、`air cargo`、`parcel and delivery`、`food and grocery distribution`、
`badge access`、`phased installation`、`stainless skid`、`DFM / design for manufacturability`。

## 七、用词的效果（本轮实证）

- 命中率最高的组合：`conveyor` + `sheet metal` + 州名 → 找到 VALCO（官网自己写「serve the conveyor and sorting industry」）
- 命中率最高的角色词：`contract manufacturer` + `fabrication` → Cupples' J&J、AmeriTex
- 完全失效的词：单独 `metal fabrication`（全是目录页）、`precision machining`（全是机加所，垂直不符）、
  单独缩写（SDG / Overkill / N3xt Level 这类，没有主体可锚定）

## 八、v3.1 增补（客户指定锚点，2026-12-17）

客户指定加入每日检索的三个词族，已写成 A1–A5 五组锚点（见 `docs/daily-search-anchors.md`）：

- **Fabrication + conveyor / sortation / baggage**：把动词 `fabrication` 和行业词硬绑，逼出「给输送/分拣/行李做件的厂」。
- **Metal Work**：美国中小加工厂首页高频原话（"custom metal work"、"metal work services"），比 `fabricator` 覆盖更广，能捞到不投 SEO 的老厂。
- **manufacturing**：往上抬一层，命中自称 `manufacturer` 的输送设备厂（既做整机又做件），转化率高于纯钣金厂。

这三个词单用都会退化（`Metal Work` 单搜出装修公司，`manufacturing` 单搜出上市公司财报），
**必须与 conveyor / sortation / baggage / material handling 之一 AND，并带州名**。

## 九、v3.2 增补（按 7 家澄清厂商的业务词扩展，2026-12-17 晚）

客户澄清了 7 家（Seetin Design Group、Overkill Fab、The Router Mill、Next Level 3、Long-Stanton、M&G Millwrights；另 Long stanton 即 Long-Stanton）。
逐家扒出它们描述自己用的词，抽出以下**还没在词库里的**，按厂商归因：

| 来源厂商 | 新增词族 | 具体词 |
|---|---|---|
| Long-Stanton（冲压-钣金 job shop） | 冲压与模具 | `metal stamping` / `progressive die` / `transfer die` / `tool and die` / `wire cut-off` / `deep draw` / `short-run stamping` |
| Long-Stanton | 二次工序与供货模式 | `powder coat` / `riveting` / `heat treating` / `spot welding` / `Kanban` / `retail-ready packaging` / `long & short production runs` |
| The Router Mill（CNC 路由+激光） | 路由加工 | `CNC routing` / `3-axis & 5-axis routing` / `nest cutting` / `vacuum hold-down` / `machined plastic & aluminum plate` |
| The Router Mill | 下单模式 | `upload your file` / `online instant quote` / `nest-cut-bend`（线上下单+套料+折弯一体） |
| Next Level 3（合同制造） | 合同制造词 | `contract manufacturing` / `on-site assembly` / `supplier-owned & managed inventory` / `transparent B.O.M.` / `DFM` |
| M&G Millwrights（安装+自制） | 安装侧复合词 | `millwright` + `custom fabrication` / `CNC laser cutting` / `equipment installation` / `maintenance` / `production capacity expansion` |
| Seetin Design Group（建筑金属） | 金属work 细分 | `architectural metal` / `stairs and railings` / `structural and finish metalwork` / `shop drawings`（深化设计） |
| Overkill Fab（改装件） | 识别噪声用 | `custom grilles` / `bumper conversions` / `emblems`——**命中这类词直接判「消费改装」，不进池** |

用法要点（本轮实证）：

1. **`metal work` 类查询必须带「结构性」限定**：`"metal work" structural` / `"metal fabrication" job shop`；
   裸词会被改装店、铁艺、艺术金属淹没（Overkill、Seetin 就是这么进来的）。
2. **冲压-钣金 job shop 是 BHS 结构件的现实产能池**：`progressive die` + `stainless` + `short run` 能捞到 Long-Stanton 这类六代老厂。
3. **「millwright + 加工」复合词是 B 类最优检索式**：`millwright ("CNC laser" OR "custom fabrication")` 一搜一个准（Cupples、M&G 都符合）。
4. **`contract manufacturing` 要配行业词**：`("contract manufacturing" OR "job shop") ("conveyor" OR "sortation" OR "parcel")`，否则全是航空航天/医疗件。
5. **线上下单平台是新形态**：`upload file instant quote laser bend` 能找到 Router Mill 这类「线上接单+实体车间」的厂，适合小批急件。
