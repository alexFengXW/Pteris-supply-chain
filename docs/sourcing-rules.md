# 采集与核实规则（能力寻源口径 v2）

这套规则决定「能不能写进站里」。宁可少写一条，也不要写一条站不住的。

## 一、方法论：从「关系反查」到「能力寻源」

| 维度 | 旧口径（已停用） | 本平台口径 |
|---|---|---|
| 起点 | 先确认是不是某集成商的供方 | 先确认**能力是否匹配** |
| 硬门槛 | 关系证据（中标文件、合作公告） | 行业垂直度 + 工序完整度（品类 A）/ live airport + BHS 实绩（品类 B） |
| 证书 | ISO / AWS 硬卡 | 只作**加分项** |
| 「查不到」 | 结论为「无收获」 | 能力匹配即**有效候选**，标待核实 |

理由：美国 BHS 集成商不公开完整供方名单，且大量钣金件自产，关系反查命中率极低；而「能力匹配的厂」在北美是可枚举集合，候选池稳定可复现。

## 二、两个品类

| | 品类 A 钣金加工商 | 品类 B 安装承包商 |
|---|---|---|
| 美国叫法 | precision sheet metal fabricator / job shop | conveyor installation contractor / millwright / rigging |
| 硬门槛 1 | 服务机场行李 / 物料搬运 / 分拣 / 输送行业 | live airport（不停航）施工记录 |
| 硬门槛 2 | 激光 + 折弯 + 焊接 + 拉丝 + 表面处理五项能闭环 | 输送机 / 分拣机 / 行李系统安装实绩 |
| 排除 | 纯 CNC 机加工、纯重型钢结构、纯冲压、纯喷粉、贸易商 | 纯土建总包、通用电气承包商、纯设备 OEM、人力中介 |

## 三、来源分级

| 级别 | 类型 | 用法 |
|---|---|---|
| S | 招标公告与中标公示、业主/机场页面、州执照数据库、合同文件 | 可作结论唯一依据 |
| A | 企业官网 Capabilities / Industries / Projects 页、官方 LinkedIn | 可作能力证据 |
| B | 行业目录（Thomasnet / MHI / Blue Book / 协会名录） | 只作线索，须回 A 级核实 |
| C | 第三方数据库（ZoomInfo / Prospeq / RocketReach 等） | **只作线索，禁止作为结论依据** |

## 四、入库前必过

1. 每条候选至少 1 个可打开原始 URL，且为 S 或 A 级
2. 行业垂直度：须在 A 级以上来源找到「服务该行业」的明确表述，**不接受推断**
3. 工序完整度：逐项确认自制 or 外协；外协写清厂名，写不清进 `todo`
4. 规模数字：取官网原文；第三方数字标「待核实」
5. 宁缺毋滥：查不到写「无法证明」，**不得用行业常识补位**

## 五、三轨来源

1. **行业目录**（找候选池）：Thomasnet 交叉 Conveyors × Sheet Metal Fabrication、MHI、CEMA、AGC/ABC、Blue Book、ENR
2. **招标与分包公示**（找关系证据）：机场 Bid/Procurement 板块、州航空局 Contract Awards、SAM.gov、MWBE/DBE 分包公示、prevailing wage 公示
3. **反向验证**（确认能力真伪）：官网 Industries/Projects/Capabilities 页、招聘 JD、州承包商执照库

> 只有轨道 1 没有轨道 3，是「名录条目」；1+3 齐备才是「有效候选」。

## 六、关键词矩阵（英文检索）

- 品类 A：`sheet metal fabricator` / `precision sheet metal` / `fiber laser cutting` / `CNC press brake` / `robotic welding` / `conveyor` / `baggage handling` / `sorting system` + 州名
- 品类 B：`conveyor installation contractor` / `millwright` / `rigging contractor` / `material handling installation` / `BHS installation` / `airport conveyor installation` + 州名或机场名

> 完整词库（角色 / 能力 / 垂直 / 规模资质 四层 + 可直接粘的检索式模板）见 `docs/keywords-expansion.md`（v3，2026-12-17）。
>
> 每日必跑的五组锚点（A1 Fabrication+conveyor / A2 Fabrication+sortation / A3 Fabrication+baggage / A4 Metal Work / A5 manufacturing）见 `docs/daily-search-anchors.md`。

## 七、拦截处理

官网被 Cloudflare / 403 / 429 拦时：直连 → 换 UA 重试 → 记 `access_status: blocked` + `blocked_reason`，**不要**把拦截当成「公司不存在」，也不要拿第三方数据库的数字替代官网事实。

## 八、本轮已知缺口

- 拉丝工序、膜厚仪型号、WPS/PQR 清单：16 家钣金厂全部未披露 → 只能靠 RFQ 补
- EMR、OSHA 30 人数、bonding capacity、州执照：13 家安装商全部未披露
- 多数厂不在官网点名 BHS 客户 → 需通过招标分包公示反查
