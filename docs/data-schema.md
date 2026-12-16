# 字段定义（数据层 v2.0.0）

SQL 是唯一事实来源，`intel.json` / `supplier-map.json` 是导出物。所有字段名以 `db/schema.sql` 为准，本文件解释口径。

## supplier_links（供应商候选）

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | TEXT | `SL001` 起，只增不改；同一主体跨品类重复时保留更贴切品类的那条 |
| `name` | TEXT | 公司全称，含 Inc./LLC 后缀 |
| `vendor_category` | TEXT | `fabricator`（钣金加工商）/ `installer`（安装承包商），不得自造 |
| `city` / `state` | TEXT | 总部城市与两字母州码；查不到写「未披露」，不猜 |
| `hq_country` | TEXT | 本平台只收美国主体，统一写「美国」 |
| `founded_year` / `employees` / `facility_sqft` / `revenue_range` | INT/TEXT | 取官网原文；第三方数据入库须标「待核实」 |
| `industries` | TEXT | 服务的行业，原文摘录，顿号分隔 |
| `role` | TEXT | 负责环节 / 工序清单 |
| `summary` | TEXT | 一句话说明它做什么、凭什么进池 |
| `certs` | TEXT | 认证，标版本；只作加分项 |
| `bhs_customers` | TEXT | 服务过的 BHS 集成商 / 机场 / 总包，原文摘录；无写「未披露」 |
| `capability_json` | TEXT | 品类专属属性（见下），JSON 字符串 |
| `score_vertical` | INT | 行业垂直度 0–5 |
| `score_process` | INT | 工序完整度 0–5（品类 B 为实绩 + 合规完整度） |
| `evidence_level` | TEXT | 只有 `已核实` / `待核实` |
| `todo` | TEXT | 还缺什么、下一步问什么 |
| `watchlist` | INT | 1 = 出局但保留；**只有写明了 `reject_reason` 才置 1** |
| `reject_reason` / `revive_condition` | TEXT | 出局原因 / 复活条件 |
| `source_url` | TEXT | 至少 1 个 A 级以上可打开 URL |
| `source_ids` | TEXT(JSON) | 指向 `sources.id`，导出时还原为数组 |
| `first_seen` / `last_checked` | TEXT | 首次入库日 / 本轮核查日 |

### capability_json

**品类 A**：`laser_max_carbon_mm`、`laser_max_ss_mm`、`laser_power_kw`、`press_tonnage`、`press_bed_ft`、`welding[]`、`brushing`、`powder_coating`（`inhouse` / `outsourced:厂名`）、`film_thickness_gauge`、`processes`（laser/bending/welding/brushing/coating，值 `inhouse` / `outsourced:厂名` / `未披露`）

**品类 B**：`service_area[]`、`airport_projects[]`（`airport` / `year` / `scope` / `amount`）、`bhs_projects`、`live_airport`、`osha30_count`、`emr`、`union_status`、`licenses[]`、`bonding_capacity_usd`、`night_work`

## sources（来源台账）

| 字段 | 说明 |
|---|---|
| `id` | `S001` 起，只增不改 |
| `url` | 必须是原公告页 / 官网页，不是聚合页 |
| `grade` | S=合同/招标公示原文；A=企业官网自述；B=第三方目录；C=仅名录提及 |
| `access_status` | `ok` / `blocked`（含 `blocked_reason`）/ `dead` |
| `note` | 这条来源能证明什么（设备型号、哪年哪个机场哪段范围） |

## map_points（地图点位）

由 `scripts/build_map.py` 从 `supplier_links` 重建，不手写。`x`/`y` 为 viewBox `0 0 1000 626` 下的 Albers 等积投影坐标；同城合并时 `names` 记全部公司。匹配不到坐标的进 `unlocated`。

## rfq_items（RFQ 清单）

`vendor_category` + `seq` 决定分组与排序；`why` 写这条问询对应的判据，`expected` 写期望回答形式。清单随判据版本走，改判据要同步改清单。
