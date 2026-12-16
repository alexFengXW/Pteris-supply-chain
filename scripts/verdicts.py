# -*- coding: utf-8 -*-
"""17 条「待核实」条目的核实结论（2026-12-16）。

核实口径（写死在这里，审计可查）：
- 已核实：能判定该条是否过 A/B 门槛的全部关键项都有来源支撑；无论结论是「过」还是「不过」。
- 观察名单：核实后明确不满足当期门槛（无垂直度 / 竞合 / 角色不符），写明出局原因与复活条件。
- 待核实：公开渠道仍拿不到判定关键项。本轮结论中没有这一类。

来源等级：A=供应商一手页面；B=权威第三方（LinkedIn 官方公司页、PitchBook、行业媒体）；
C=聚合数据库/名录（Thomasnet、LeadIQ、Prospeo 等），仅用于交叉印证，不作单一依据。
"""
ASOF = "2026-12-16"

V = {}

# ───────────────────────── 品类 A：精密钣金加工商 ─────────────────────────
V["SL002"] = dict(
    verdict="watch", watchlist=1, scores=(1, 3),
    facts=dict(
        founded_year=1981, employees=30, facility_sqft=None,
        revenue_range="US$5-9.9M",
        industries="食品与饮料设备（NSF）/ 交通运输（机车）/ 商用设备 / 航空航天 / 军事",
        role="光纤激光下料 / 折弯 / TIG·MIG 焊接 / 喷塑 / 机加工 / 总装",
        certs="ISO 9001:2015（LinkedIn 公司页自述，未取得证书编号）；NSF 认证（Thomasnet 名录口径）；ITAR 自述未获证实——本轮在所有可及来源中均未找到 ITAR 注册证据，已从记录中撤下",
        summary="亚特兰大 College Park 的全流程钣金厂，1981 年成立、10–49 人、营收约 US$5–9.9M；激光/折弯/焊接/喷塑/机加工/总装齐全，服务交通运输与食品设备。但公开信息里没有任何分拣、行李或输送系统的垂直证据。官网原文因 Cloudflare 拦截未取到，本轮以 LinkedIn 官方公司页与 Thomasnet 名录交叉印证。",
        todo="① 官网 /industries/ 与 /about/ 原文仍需人工浏览器复核（Cloudflare 拦截）；② 首问：是否给分拣/行李系统集成商供过框架、侧板、托盘件；③ 索取 ISO 9001:2015 证书编号与发证机构；④ 撤回原「ITAR 注册」自述或补注册号；⑤ 索取设备清单（激光功率、折弯吨位台面）与膜厚仪型号。",
    ),
    reason="无任何分拣/行李/输送垂直证据；ITAR 自述未获证实；官网原文未取到",
    revive="若确认曾为 BHS/分拣集成商供件，或客户名单出现输送/物流自动化 OEM，可回到候选池",
    sources=[
        dict(url="https://www.linkedin.com/company/starflex-fabrication-inc/", title="Starflex Fabrication, Inc. — LinkedIn 官方公司页", publisher="LinkedIn", kind="公司页", grade="B",
             quote="Founded in 1981, Starflex Fabrication is a full-service provider of custom metal fabrication, machining, welding, powder coating, and assembly. … Our team of ISO 9001:2015-certified experts delivers precision parts through advanced SolidWorks design, AMADA laser cutting, and ASC-certified MIG/TIG welding."),
        dict(url="https://www.thomasnet.com/suppliers/indiana/all-cities/electronic-electrical-enclosure-fabrication-95921755", title="Thomasnet 名录：Starflex Fabrication, Inc.（电子电气机柜钣金）", publisher="Thomasnet", kind="名录", grade="C",
             quote="Capabilities include fiber laser cutting, press brake forming, and TIG or MIG welding. … Serves aerospace, food, beverage, locomotive, and transportation industries."),
        dict(url="https://www.scrapmonster.com/amp/company/98216", title="Starflex Fabrication 公司简介（1981 年成立、自有卡车）", publisher="ScrapMonster", kind="名录", grade="C",
             quote="We have been providing superior products and outstanding customer service since 1981. … Our process includes all aspects of manufacturing, QC with record retention, and powder coating."),
    ],
)

V["SL003"] = dict(
    verdict="watch", watchlist=1, scores=(0, 4),
    facts=dict(
        founded_year=1991, employees=None, facility_sqft=None,
        industries="通用工业与商业设备（官网仅写「a large variety of industries」，无具体行业页）",
        role="激光下料 / 转塔冲 / 折弯（含机器人折弯与压力机折弯）/ 硬件压铆 / CNC 加工 / 螺柱焊 / 机器人焊 / 手工 MIG·TIG / 喷塑 / 包装与总装",
        certs="未披露——官网无质量体系页，未见 ISO 9001 / AS9100 / UL 任何表述",
        summary="Cumming（亚特兰大北郊）的全流程精密钣金厂，1991 年成立。工序覆盖完整（激光、冲、机器人折弯、机器人焊与手工 MIG/TIG、喷塑、去毛刺、机加工、压铆、总装），是本批候选中折弯自动化程度较高的一家。但官网通篇没有质量体系认证信息，也没有任何行业垂直证据。",
        todo="① 首问质量体系：是否有 ISO 9001（官网无任何表述，需直接问）；② 问是否服务过物料搬运/分拣/行李行业；③ 索取设备清单（激光功率、折弯吨位与台面、机器人折弯品牌）；④ 补厂房面积与人数；⑤ 索取 WPS/PQR 与膜厚检测记录。",
    ),
    reason="官网未列任何质量体系认证；无垂直行业证据",
    revive="取得 ISO 9001 证书或 BHS 集成商供货记录后可回到候选池",
    sources=[
        dict(url="http://accufab-ga.com/", title="Accufab Inc. — 官网首页（全流程精密钣金）", publisher="Accufab Inc.", kind="官网", grade="A",
             quote="Accufab Inc. is a full service precision sheet metal fabrication company established in 1991 and is located in Cumming, Ga."),
        dict(url="http://accufab-ga.com/", title="Accufab 服务清单（页内导航）", publisher="Accufab Inc.", kind="官网", grade="A",
             quote="Laser Cutting … Punch/Laser Combo Machine … Panel Forming … Robot Bending … Press Brake … Hardware Insertion … CNC Machining … Stud Welding … Robot Welding … Manual Weld MIG & TIG … Powder Coating … Packaging & Assembly"),
    ],
)

V["SL004"] = dict(
    verdict="watch", watchlist=1, scores=(3, 2),
    facts=dict(
        founded_year=1970, employees=34, facility_sqft=120000,
        revenue_range="US$10-25M（LeadIQ / Prospeo 估算）",
        industries="物料搬运设备（自有整机）/ 通用工业钣金件与总成",
        role="自有物料搬运设备的设计与制造 + 客户图纸钣金件与完整总成",
        certs="未披露（官网被 Cloudflare 拦截，认证页未取到）",
        summary="New Albany（印第安纳）的**物料搬运设备制造商**，1970 年成立、员工 34 人、厂房 12 万平方英尺、员工持股、非工会。它自己设计并制造物料搬运设备，不是纯钣金外协厂——与 Pteris 存在竞合。2019 年 11 月收购路易斯维尔 Lauyans & Co.，2025 年 5 月仍有 HS 8431 类（起重搬运机械零件）出口记录，说明其制造与外贸仍在运行。官网及 http/https 双协议均被 Cloudflare 拦截，本轮全部事实来自第三方数据库与新闻。",
        todo="① 官网原文仍需人工浏览器复核（Cloudflare 拦截）；② 关键判定：是否愿意承接「非自有整机」的第三方钣金件外协（竞合是唯一障碍）；③ 索取设备清单（激光功率、折弯吨位、膜厚仪型号）；④ 核实 2019-11 收购 Lauyans 后的主体与产能合并情况，建 entity_aliases；⑤ 成立年份 1970/1971 两说：以第三方数据库 1970 为准，待一手确认。",
    ),
    reason="自身即物料搬运设备制造商（竞合），非纯钣金外协；官网原文被 Cloudflare 拦截",
    revive="若明确愿意承接第三方钣金件（非自有整机）外协，可直接进候选池",
    sources=[
        dict(url="https://www.leadiq.com/c/w-m-kelley/64518c75be10691471a13fa3", title="W. M. Kelley — 公司与员工规模（LeadIQ）", publisher="LeadIQ", kind="数据库", grade="C",
             quote="In a 120,000-square-foot facility, it designs and builds material handling equipment, custom metal fabrication components, and complete assemblies … It is an employee-owned, non-union facility established in 1970"),
        dict(url="https://prospeo.io/c/w-m-kelley", title="W. M. Kelley — 公司自述与规模（Prospeo 转载企业自述）", publisher="Prospeo", kind="数据库", grade="C",
             quote="Within our 120,000 sq. ft. facility, you'll find the technology and expertise to design and build whatever you need … we specialize in the design and manufacture of material handling equipment, custom metal fabrication components and complete assemblies."),
        dict(url="https://www.leadiq.com/c/w-m-kelley/64518c75be10691471a13fa3", title="并购：W.M. Kelley 收购 Lauyans & Co.（2019-11-08，引 bizjournals）", publisher="LeadIQ / Louisville Business First", kind="新闻", grade="B",
             quote="New Albany, Indiana-based W.M. Kelley, a metal manufacturer, has acquired Louisville-based Lauyans & Co."),
        dict(url="https://www.52wmb.com/supplier/212864712", title="出口记录：HS 84313900 搬运机械零件至巴西（2025-05-01）", publisher="外贸邦（海关数据）", kind="海关数据", grade="C",
             quote="wm kelley company/lauyans&company … 2025-05-01 … HS编码 84313900 … 产品描述 PARTES RECONHECÍVEIS COMO EXCLUSIVA OU PRINCIPALMENTE DESTINADAS ÀS MÁQUINAS E APARELHOS DAS POSIÇÕES 8425 A 8430"),
    ],
)

V["SL012"] = dict(
    verdict="watch", watchlist=1, scores=(3, 2),
    facts=dict(
        founded_year=2003, employees=None, facility_sqft=None,
        industries="自动化物料搬运系统（热处理线、装配线、托盘/货架、输送机）",
        role="系统与设备的设计制造：皮带/链式输送机、CDLR、转运车与转台、垂直升降与堆垛机、货架与吊挂钢结构",
        certs="未披露（官网无认证页）",
        summary="密歇根 Coopersville 的物料搬运系统与设备制造商，2003 年起自建，官网把产品线拆成 Systems（自动化热处理单元、面板线、机器人不锈钢立库等）与 Equipment（皮带/链式输送、CDLR、转运车、垂直升降）两大类。它是**设备制造方**，与 Pteris 存在竞合；没有任何机场行李项目证据，也未表示愿做纯钣金外协。",
        todo="① 关键判定：是否愿意承接第三方钣金件外协（当前定位是整机与系统制造，竞合明显）；② 索取钣金设备清单（激光功率、折弯吨位台面）与喷塑自有性；③ 补人数与厂房面积；④ 问是否服务过机场行李或包裹分拣项目。",
    ),
    reason="系统/设备制造商（竞合），无机场行李项目证据，外协意愿未明",
    revive="若开放纯钣金外协（非整机）或出现机场行李项目记录",
    sources=[
        dict(url="https://www.ccmich.com/equipment/", title="Conveyor Concepts of Michigan — Equipment（公司与产品线）", publisher="Conveyor Concepts of Michigan", kind="官网", grade="A",
             quote="Since 2003, Conveyor Concepts of Michigan has been designing and building custom equipment and products to complete automated materials handling systems."),
        dict(url="https://www.ccmich.com/equipment/", title="同上：设备品类清单", publisher="Conveyor Concepts of Michigan", kind="官网", grade="A",
             quote="We design and build conveyors, lifts, transfers, cross overs, turntables, structural steel headers and hangers, carts and racks along with specialty, custom equipment built and designed in house"),
    ],
)

V["SL013"] = dict(
    verdict="watch", watchlist=1, scores=(1, 3),
    facts=dict(
        founded_year=None, employees=None, facility_sqft=None,
        industries="电气机柜与机箱、面板、支架、底盘（自主产品名录）；无行业垂直页",
        role="激光下料 / CNC 折弯（10 英尺、八轴）/ 压铆与螺柱焊 / TIG·MIG·点焊 / 喷塑 / 工程支持",
        certs="未披露（官网无认证页）",
        summary="宾州 Kittanning 的钣金厂，官网只列服务与产品（机柜、面板、支架、底盘），折弯能力明确：八轴 CNC 折弯机、可折 10 英尺长件、离线编程。设备侧信息偏薄——激光功率、吨位、人数、成立年份全未披露，也没有任何行业垂直证据与质量体系认证。",
        todo="① 索取设备清单（激光功率、折弯吨位台面、膜厚仪）；② 补成立年份、人数、厂房面积、营收；③ 确认喷塑自有还是外协；④ 问 specialty 类客户是否为输送/分拣集成商；⑤ 问是否有 ISO 9001。",
    ),
    reason="无垂直行业证据；规模与认证均未披露",
    revive="若确认服务过输送/分拣集成商，或取得 ISO 9001",
    sources=[
        dict(url="https://edgefab.com/services/", title="On The Edge Fabrication — Services", publisher="On The Edge Fabrication", kind="官网", grade="A",
             quote="Our Services Include: Laser Cutting / CNC Bending / Fastener Insertion / Welding / Powder Coating / Engineering"),
        dict(url="https://edgefab.com/services/cnc-bending/", title="On The Edge — CNC Bending（折弯能力）", publisher="On The Edge Fabrication", kind="官网", grade="A",
             quote="Our CNC brake press is able to bend pieces up to ten feet long. Our brake has eight axis CNC control and offline programming which allows us to quickly turn even very complicated parts from flat to finish with no errors."),
        dict(url="https://edgefab.com/services/welding/", title="On The Edge — Welding（焊接工艺）", publisher="On The Edge Fabrication", kind="官网", grade="A",
             quote="Our welding department is stocked with the latest technology in Tig, Mig, and spot welding along with decades of hands on experience in several industries."),
    ],
)

V["SL014"] = dict(
    verdict="watch", watchlist=1, scores=(2, 4),
    facts=dict(
        founded_year=None, employees=None, facility_sqft=None,
        industries="物料搬运与输送、仓储配送、食品加工与卫生级、包装与自动化、机械设备、研发试验",
        role="激光/等离子/水刀下料 / 折弯 / AWS 认证焊接（TIG·MIG·purge 卫生级）/ 金属表面处理 / 机加工 / 现场安装支持与产线改造",
        certs="AWS 认证焊工（官网原文 AWS-certified craftsmen / AWS-certified welders）；未见 ISO 9001 等体系认证",
        summary="宾州 York 的第三代家族钣金厂，工会车间，官网明确列出「Material Handling & Conveying」行业，并有「产线改造与防损」服务页直接写 conveyor modifications、现场测量与安装支持。工序侧最强的是焊接（AWS 认证、含卫生级 purge 焊）与三种切割（激光/等离子/水刀）。短板是没有机场行李项目、没有 ISO 体系认证，项目案例页只有防护栏、风扇罩、烤箱门这类零散件。",
        todo="① 确认是否服务过分拣/行李集成商（当前只有物料搬运行业页，无项目级证据）；② 索取 ISO 9001 状态（官网未见）；③ 索取设备清单（激光功率、折弯吨位台面）与膜厚仪；④ 补成立年份、人数、厂房面积；⑤ 问 union 车间的排班与加班约束（影响急单响应）。",
    ),
    reason="有物料搬运/输送行业经验与安装能力，但无机场行李项目与项目级证据；无 ISO 体系认证",
    revive="若确认曾服务分拣/行李集成商，或取得 ISO 9001，可回到候选池（焊接与安装支持是其强项）",
    sources=[
        dict(url="https://kottcampsheetmetal.com/about/", title="Kottcamp Sheet Metal — 关于（行业清单）", publisher="Kottcamp Sheet Metal", kind="官网", grade="A",
             quote="INDUSTRIES WE SERVE … Material Handling & Conveying / Warehousing & Distribution Facilities / Packaging & Automation"),
        dict(url="https://kottcampsheetmetal.com/services/certified-welding/", title="Kottcamp — Certified Welding（AWS 认证）", publisher="Kottcamp Sheet Metal", kind="官网", grade="A",
             quote="Structural, sanitary, and precision welding handled by AWS-certified craftsmen."),
        dict(url="https://kottcampsheetmetal.com/services/industrial-line-improvements-loss-prevention/", title="Kottcamp — 产线改造与防损（含输送机改造）", publisher="Kottcamp Sheet Metal", kind="官网", grade="A",
             quote="Conveyor modifications … With a union crew, decades of industrial experience, and strict quality standards, we deliver improvements that hold up in real operating conditions."),
        dict(url="https://kottcampsheetmetal.com/capabilities/", title="Kottcamp — 加工能力（切割/成形/焊接/装配）", publisher="Kottcamp Sheet Metal", kind="官网", grade="A",
             quote="CNC plasma cutting / Laser cutting (high precision) … Press brake forming … TIG, MIG, and purge welding (food-safe) … AWS-certified welders"),
    ],
)

V["SL015"] = dict(
    verdict="watch", watchlist=1, scores=(1, 4),
    facts=dict(
        founded_year=None, employees=None, facility_sqft=None,
        industries="医疗设备（ISO 13485）、工业自动化、电气、HVAC、NEMA 机柜与箱体",
        role="激光与转塔冲复合下料 / 折弯成形 / 12 个焊接工位（碳钢、不锈钢、铝）/ 六段前处理 + 双喷房自有喷塑 / 总装",
        certs="ISO 9001、ISO 13485:2016（官网明示）",
        summary="威斯康星 Kiel 的合同钣金厂，医疗与工业双主线，ISO 9001 + ISO 13485 双证。工序侧在本批里属于最完整的一档：激光冲复合机、12 个焊接工位、六段前处理洗 + 两个喷房的自有喷塑线，成形公差标到 ±0.030。唯一硬伤是垂直度——服务行业是医疗、电气、自动化、HVAC，没有任何输送/分拣/行李证据。",
        todo="① 问是否服务过输送/物料搬运行业（当前行业页无此条）；② 补激光功率、折弯吨位台面、厂房面积与人数；③ 索取 WPS/PQR 覆盖清单与膜厚检测记录（自有喷塑线是加分项）；④ 确认是否接非医疗类小批量急单（医疗体系对变更管控较严）。",
    ),
    reason="无输送/分拣垂直证据（医疗与工业为主）；双 ISO 与自有喷塑线是能力加分项",
    revive="若其 OEM 客户群含物料搬运/分拣设备商，可回到候选池",
    sources=[
        dict(url="https://www.huimfg.com/", title="HUI Manufacturing — 首页（能力和认证）", publisher="HUI Manufacturing", kind="官网", grade="A",
             quote="HUI does in-house powder-coating and finishing. With a six-stage pretreatment washer, two powder-coating rooms, and expert technicians … we are an ISO 9001 and ISO 13485 certified shop"),
        dict(url="https://www.huimfg.com/equipment-and-capabilities", title="HUI — 设备与能力（12 个焊接工位、激光冲复合）", publisher="HUI Manufacturing", kind="官网", grade="A",
             quote="12 weld stations manned by skilled and experienced welders. Carbon steel, stainless, and aluminum. … Highly efficient automated machine with robust laser and punching technology."),
        dict(url="https://www.huimfg.com/about", title="HUI — 关于（服务行业）", publisher="HUI Manufacturing", kind="官网", grade="A",
             quote="We serve the electrical, automation, HVAC industries, and more."),
    ],
)

V["SL016"] = dict(
    verdict="watch", watchlist=1, scores=(1, 3),
    facts=dict(
        founded_year=1977, employees=None, facility_sqft=None,
        industries="赌场与建筑业（历史客户）、政府机构、通用工业；无输送/分拣行业页",
        role="重载折弯（50–1500 吨压力机折弯为主）/ 焊接与总装 / 冲压 / 自有喷砂与油漆 / 喷塑外协",
        certs="Clark County approved fabricator（官网自述）；未披露 ISO 等体系认证",
        summary="拉斯维加斯的第二代钣金厂（前身 A & N Fabrication），1977 年至今。特点非常突出：以折弯为核心，压力机折弯能力 50–1500 吨，鱼龙混杂的重载件是它的主场；焊接、喷砂、油漆、冲压自有，喷塑走长期外协。短板是激光下料与拉丝未见披露，且没有任何输送/分拣行业证据，认证只有 Clark County 认可资质。",
        todo="① 索取设备清单（激光/水刀规格、折弯吨位与台面）；② 补厂房面积与人数；③ 确认 sanitary conveyor 类客户是否为分拣/行李集成商；④ 确认喷塑外协厂名与前处理工艺；⑤ 问是否具备激光下料（当前只见冲压与折弯）。",
    ),
    reason="以折弯为主、激光与拉丝未披露、喷塑外协；无垂直行业证据",
    revive="若补齐激光下料与拉丝自有能力，且确认服务分拣行业，可回到候选池",
    sources=[
        dict(url="https://www.vegascustomfab.com/", title="Vegas Custom Fabrication — 首页（1977 年、50–1500 吨折弯）", publisher="Vegas Custom Fabrication", kind="官网", grade="A",
             quote="Since 1977, Vegas Custom Fabrication (previously doing business as A & N) has been the industry leader for heavy duty, precision press brake forming and bending services. Our investment and expertise in an extensive line of high performance press brakes ranging in capacity from 50 to 1,500 tons"),
        dict(url="https://www.vegascustomfab.com/services-we-offer/", title="Vegas Custom Fabrication — 服务清单（喷砂/油漆/冲压自有，喷塑外协）", publisher="Vegas Custom Fabrication", kind="官网", grade="A",
             quote="Vegas Custom Fabrication brings full service offerings include in-house sand blasting, painting, and punching, with long standing vendor partnerships for powder coating"),
    ],
)

# ───────────────────────── 品类 B：BHS 安装承包商 ─────────────────────────
V["SL101"] = dict(
    verdict="candidate", watchlist=0, scores=(4, 4),
    facts=dict(
        founded_year=2000, employees=None, facility_sqft=None,
        industries="机场行李（BHS）/ 包裹（parcel）/ 电商履约中心",
        role="BHS 安装总包与分包：值机到行李提取全段、TSA Re-Cap、TSA 在线安检（Inline Screening）、集成与项目管理",
        certs="未披露体系认证；自述持有全 50 州承包商执照或州备案（Contractor's License or state acknowledgement certificate in all 50 states）",
        bhs_customers="自述具备「从既有系统扩容到交钥匙 BHS 安装」的完整经验，覆盖值机、分拣、make-up 与行李提取，含 TSA Re-Cap 与在线安检；未点名具体机场",
        summary="孟菲斯的物料搬运安装与集成商，2000 年成立，官网设有专门的机场行李行业页，明确写「从既有系统扩容到交钥匙 BHS 安装」，覆盖 TSA Re-Cap 与在线安检，客户评价区同时出现 parcel 客户与 baggage 客户。50 州执照/州备案是它区别于小型安装队的关键资质。本轮唯一遗憾是官网未列机场名与合同额。",
        todo="① 项目级证据：索取机场名 + 年份 + 范围 + 合同额（官网只到能力表述，未点名机场）；② 核 OSHA 30 持证人数、EMR 三年值、工会/开放 shop；③ 索取 bonding capacity 与近三年最大单项合同额；④ 核实 50 州执照的具体州清单（哪几州是执照、哪几州是备案）。",
    ),
    reason="",
    revive="",
    sources=[
        dict(url="https://diversifiedconveyors.com/industries/", title="Diversified Conveyors — Industries（机场行李页）", publisher="Diversified Conveyors International", kind="官网", grade="A",
             quote="DCI has experience in baggage handling that ranges from expanding existing systems to delivering turnkey BHS installations. We cover every facet, from check-in to baggage claim … Our solutions encompass Inbound and Outbound systems, TSA Re-Caps, and TSA Inline Screening."),
        dict(url="https://diversifiedconveyors.com/installation-services/", title="DCI — Installation Services（50 州执照）", publisher="Diversified Conveyors International", kind="官网", grade="A",
             quote="What sets DCI apart is our nationwide reach. We hold a Contractor's License or state acknowledgement certificate in all 50 states."),
        dict(url="https://diversifiedconveyors.com/about-us/", title="DCI — About Us（成立年份与团队规模）", publisher="Diversified Conveyors International", kind="官网", grade="A",
             quote="Since our inception in the year 2000, we have consistently demonstrated our ability to deliver successful projects across a diverse spectrum of commercial and industrial markets."),
    ],
)

V["SL102"] = dict(
    verdict="candidate", watchlist=0, scores=(3, 2),
    facts=dict(
        founded_year=2015, employees=None, facility_sqft=None,
        industries="机场行李（BHS）/ 包裹与单元配送 / 货运集装箱 / 制药 / 食品 / 服装悬挂输送",
        role="BHS 与输送机的安装、维修、系统审计、翻新、预防性维护、项目管理、拆除改造、millwright 全套",
        certs="未披露（官网无认证页，未见 ISO/OSHA 表述）",
        bhs_customers="自述专营机场行李处理系统，产品面覆盖斜面扫描、斜板/平板装置、make-up、提取转盘、值机输送、通用输送、倾翻托盘分拣；未点名机场",
        summary="康涅狄格 Bristol 的安装与维护公司，2015 年 5 月成立，规模不大但定位极准：官网从标题到服务页都写「specializing in airport baggage handling systems」，产品面把 BHS 的每一段都列了出来（扫描、斜板、平板、make-up、提取、值机、通用输送、倾翻托盘分拣）。这是本批里垂直度表述最直接的小型安装商，但缺机场名、缺认证、缺规模数据。",
        todo="① 项目级证据：索取机场名 + 年份 + 范围（首选 Bradley BDL、T.F. Green PVD 等新英格兰机场）；② 补员工数、OSHA 30 持证人数、EMR；③ 核实 CT 州执照类别与编号、bonding capacity；④ 问是否有夜间天窗作业经验（live airport 的关键约束）。",
    ),
    reason="",
    revive="",
    sources=[
        dict(url="https://ctconveyor.com/page/about", title="CT Conveyor — About Us（2015 年成立、专营 BHS）", publisher="CT Conveyor, LLC", kind="官网", grade="A",
             quote="CT Conveyor LLC has been providing high quality workmanship to our customers since May 2015. We are a full-service installation and maintenance company, specializing in airport baggage handling systems, conveyors, vertical lifts, carousels, dock levelers and lift platforms."),
        dict(url="https://ctconveyor.com/", title="CT Conveyor — 首页（行业与 BHS 产品面）", publisher="CT Conveyor, LLC", kind="官网", grade="A",
             quote="Industries Served: Airport Baggage Handling, Package/Unit Distribution, Cargo/Container Handling … Airport Baggage Handling: Incline Scanning Systems, Slope Plate Devices, Flat Plate Devices, Make-Up Units, Claim Units, Check-in Conveyors, General Transport Conveyors"),
    ],
)

V["SL104"] = dict(
    verdict="candidate", watchlist=0, scores=(5, 4),
    facts=dict(
        founded_year=None, employees=None, facility_sqft=None,
        industries="机场（BHS、货运、登机桥）/ 数据中心 / 电力 / 管道 / 水务 / 活动桥梁",
        role="BHS 机械安装承包商：值机与喂料输送、分拣、make-up、提取转盘的新装与分期更换；安检与 EDS 在线输送；自助行李托运；货运与货架；平台/走道/钢结构；GPS 放样、吊装、调试",
        certs="自述工会承包商（millwright / pipefitter / boilermaker / ironworker）；有 AWS 认证检验员与 API 代码作业能力（管道业务）；OSHA 30 人数与 EMR 未披露",
        bhs_customers="点名机场：BOS、JFK、LGA、EWR、PHL、BWI、DCA、ATL、MIA、ORD、MDW、IAH、LAS、PDX、SEA、HNL、PVD",
        summary="麻省 Avon 的多工种工会承包商，是本轮核实中最强的一家：官网直接列出 20 余个点名机场项目（BOS、JFK、LGA、EWR、PHL、BWI、DCA、ATL、MIA、ORD、MDW、IAH、LAS、PDX、SEA、HNL、PVD），并写明「机场改造是分期做的，旧输送拆掉、新输送在不中断运营的航站楼里装进去」——这正是 live airport 作业的定义。自有机电与钢结构工种（millwright、ironworker），一个承包商负责整个机械范围。",
        todo="① 索取 OSHA 30 持证人数、EMR 三年值、工会协议对排班的约束；② bonding capacity 与近三年机场单项合同额区间；③ 核 MA/NJ/WA 三地执照与各州备案状态；④ 索取 2 个近期机场项目的联系人作背调（首选 LAS、SEA、PHL）。",
    ),
    reason="",
    revive="",
    sources=[
        dict(url="https://www.ipclydon.com/services/baggage-material-handling", title="IPC Lydon — 行李与物料搬运（点名机场 + 20 余项目清单）", publisher="IPC Lydon", kind="官网", grade="A",
             quote="IPC Lydon is the mechanical installation contractor for baggage handling systems (BHS), air cargo systems and conveyor lines. We have worked at airports from Boston Logan, JFK, LaGuardia and Newark to Atlanta, Las Vegas, Portland, Seattle-Tacoma and Honolulu."),
        dict(url="https://www.ipclydon.com/services/baggage-material-handling", title="同上：项目清单（节选）", publisher="IPC Lydon", kind="官网", grade="A",
             quote="JFK Terminal 5 EDS Phases 1–5 … ATL BHS C/B/T Transfer Project — Hartsfield-Jackson International Airport (ATL) … PHL Term B/C Make-ups — Philadelphia International Airport (PHL) … Seattle, WA BOP Phase 2 — Seattle-Tacoma Airport (SEA)"),
        dict(url="https://www.ipclydon.com/services/baggage-material-handling", title="同上：分期改造在不中断运营的航站楼内实施", publisher="IPC Lydon", kind="官网", grade="A",
             quote="Airport retrofits are planned in phases, so old conveyor can come out and new conveyor go in around a working terminal. Our own millwrights and ironworkers do the rigging, setting, alignment and steel, so one contractor answers for the whole mechanical scope."),
    ],
)

V["SL105"] = dict(
    verdict="watch", watchlist=1, scores=(4, 3),
    facts=dict(
        founded_year=None, employees=None, facility_sqft=None,
        industries="机场行李（BHS）设备制造 + 安装 + 维护；另有货运与机场配套",
        role="BHS 设备制造（值机、转盘/提取、通用输送、排队输送、分拣装置、辅助设备、电气控制）+ 安装 + 维保",
        certs="未披露（官网无认证页）",
        bhs_customers="自述「在全世界机场制造、安装并维护 BHS」，客户以 logo 墙呈现，未在文字中点名机场",
        summary="威奇托的 BHS **设备制造商**，同时做安装与维保，自称 35 年以上 BHS 维保经验，产品线覆盖值机输送、斜面/托盘转盘、通用输送、排队、分拣装置与电气控制。问题在角色：它是设备厂（OEM），与 Pteris 是同一层的竞争者，不会给竞争对手装系统。作为行业情报与分包（其产能吃紧时）对象有价值，作为安装承包商不成立。",
        todo="① 角色判定：确认是否承接「第三方品牌」BHS 的安装（OEM 通常只装自有设备）；② 若只装自有设备，转为竞品情报跟踪，不再走 RFQ；③ 索取其美国项目机场清单与近三年规模；④ 记录其分拣装置产品型号，供技术对标。",
    ),
    reason="BHS 设备制造商（OEM，竞合），通常只安装自有设备；非第三方安装承包商",
    revive="若明确承接第三方品牌 BHS 安装分包，可回到安装商候选池",
    sources=[
        dict(url="https://gsairportconveyor.com/about/", title="G&S Airport Conveyor — About Us（制造+安装+维护）", publisher="G&S Airport Conveyor", kind="官网", grade="A",
             quote="We have manufactured, installed, and maintained baggage handling systems in airports around the world. Our fully integrated, turnkey solutions are custom-tailored to each airport's unique needs."),
        dict(url="https://gsairportconveyor.com/bhs-maintenance/", title="G&S — BHS Maintenance（35 年维保经验）", publisher="G&S Airport Conveyor", kind="官网", grade="A",
             quote="G&S Airport Conveyor offers baggage handling system maintenance and operational services. … We have over 35 years of experience on BHS maintenance and repairs."),
        dict(url="https://gsairportconveyor.com/products/", title="G&S — Products（自有 BHS 设备线）", publisher="G&S Airport Conveyor", kind="官网", grade="A",
             quote="Product solutions for your airport. Check-in Solutions / Carousels / Baggage Claim / General Transport / Sortation Devices / Auxiliary Equipment / Electrical Controls"),
    ],
)

V["SL106"] = dict(
    verdict="watch", watchlist=1, scores=(1, 1),
    facts=dict(
        founded_year=1980, employees=None, facility_sqft=None,
        industries="汽车制造厂内输送线（摩擦输送、面板线）、一般制造业",
        role="厂内输送系统的安装、改造、调试、预防性维护；面板件加工与备件供应",
        certs="ISO 9001（母公司 NKC of America 体系）；具体证书范围未披露",
        bhs_customers="无（官网全部语境为 Automotive 与 manufacturing，无机场/行李表述）",
        summary="NKC 的美国子公司（1980 年孟菲斯设立），装的是自家摩擦输送与汽车厂内输送线，官网安装页通篇讲汽车与制造业的停产改造窗口，没有一句提到机场或行李。按 B 类（BHS 安装承包商）门槛，垂直度为 0。保留在观察名单是因为它具备大厂停工窗口内的安装组织能力，未来若切入机场货运或包裹分拣可复活。",
        todo="① 若仍要保留：直接问是否有 baggage 或 air cargo 项目（当前证据为零）；② 确认 ISO 9001 证书范围是否覆盖安装服务；③ 补员工数、OSHA 30、EMR、工会状态；④ bonding 与 TN 执照号。",
    ),
    reason="主业为汽车厂内输送线安装，官网无任何机场/行李证据，B 类垂直度为 0",
    revive="若出现机场货运或行李项目记录（哪怕分包），可重新评估",
    sources=[
        dict(url="https://www.nkcusa.com/services/installation/", title="NKC Installation — 安装服务（汽车与制造业语境）", publisher="NKC of America", kind="官网", grade="A",
             quote="Reduced capital equipment budgets, increasing need to maximize conveyor up-time and extended system life cycle demands are commonplace in today's Automotive and other manufacturing industry sectors."),
        dict(url="https://www.nkcusa.com/about-us/", title="NKC of America — 沿革（1980 年孟菲斯设立）", publisher="NKC of America", kind="官网", grade="A",
             quote="NKC of America, Inc. (NAI) was the first overseas subsidiary of the NKC group to be formed. NAI was established in Memphis, Tennessee in 1980, as a sales office for the Conveyor Division."),
    ],
)

V["SL107"] = dict(
    verdict="candidate", watchlist=0, scores=(4, 3),
    facts=dict(
        founded_year=2017, employees=60, facility_sqft=None,
        industries="机场行李与货运、快递包裹、食品加工、仓储配送、集料与大宗物料",
        role="BHS/货运高速自动化系统的安装、维护、24 小时抢修；RFID 与条码实施、行李 X 光与 EDS/ETS；登机桥（PBB）零部件与维修；三地分部（维护/安装/设计建造）",
        certs="未披露体系认证；自述与 TSA、DHS、机场管理局及大型设备商/集成商协同作业",
        bhs_customers="自述其项目经理与安装班组参与拉斯维加斯麦卡伦国际机场（现 Harry Reid，LAS）全球首个 RFID 在线行李系统；社媒显示其班组常驻盐湖城机场（SLC）作业",
        summary="路易斯安那 Covington 的物料搬运服务商，2017 年成立、约 60 人，分维护、安装、设计建造三个分部，服务面从机场行李、货运、快递包裹到食品加工。项目级证据有两条：官方 LinkedIn 自述参与麦卡伦（LAS）全球首个 RFID 在线行李系统；社媒明确写其班组在 SLC 机场现场作业。需要注意：PitchBook 记载其已于 2026-06-02 被 Caljan 收购，现为运营子公司——投标主体与竞合关系都要重新确认。",
        todo="① 主体确认：被 Caljan 收购后是否仍以 WyCo 名义独立投标、是否受集团客户冲突限制（Caljan 本身做行李与伸缩输送）；② 索取 LAS、SLC 两个项目的年份、范围与合同额；③ 补 OSHA 30 人数、EMR 三年值、工会状态；④ LA 州执照号与 bonding capacity；⑤ 三地分部（LA / UT / CA）各自的派驻能力。",
    ),
    reason="",
    revive="",
    sources=[
        dict(url="https://www.wyco.biz/services", title="WyCo Services — Services（机场行李/货运/RFID/EDS 全范围）", publisher="WyCo Services", kind="官网", grade="A",
             quote="WyCo Services provides fully integrated material handling solutions for High-Speed Automated Cargo and Material Handling systems while incorporating TSA and DHS security approved equipment. Such systems include Jet Bridges, Airport Baggage, Air Cargo … with expertise in Radio Frequency Identification (RFID), Barcode Scanning implementation, Baggage X-ray screening, EDS, and ETS."),
        dict(url="http://www.linkedin.com/company/wycoservices", title="WyCo Services — LinkedIn 官方公司页（麦卡伦 RFID 在线行李系统）", publisher="LinkedIn", kind="公司页", grade="B",
             quote="WyCo's project managers and installation crews were involved in the first RFID in-line baggage system at the McCarran International Airport in Las Vegas, Nevada."),
        dict(url="https://pitchbook.com/profiles/company/365464-54", title="WyCo Services — 被 Caljan 收购（2026-06-02）、60 人、2017 年成立", publisher="PitchBook", kind="数据库", grade="B",
             quote="WyCo Services was acquired on 02-Jun-2026. Who acquired WyCo Services? WyCo Services was acquired by Caljan. … WyCo Services has 60 total employees."),
    ],
)

V["SL108"] = dict(
    verdict="watch", watchlist=1, scores=(1, 2),
    facts=dict(
        founded_year=None, employees=None, facility_sqft=None,
        industries="通用物料搬运（配送中心、制造厂），无机场行业页",
        role="输送机安装、拆除、维修、预防性维护；钢结构安装与 millwright 作业",
        certs="TN 持牌承包商（类别：Conveyors / Erection of Structural Steel / Millwright Work）；自述有数名 30 小时 OSHA 持证员工、监工与工长持 10 小时证；未见 ISO 体系认证",
        bhs_customers="无（官网仅有集成商系统的安装/维修经验：Rapistan/Dematic、Intelligrated、Hytrol、Diamond Phoenix）",
        summary="田纳西 Springfield 的输送机安装与维护承包商，执照类别写得很实（输送机、钢结构安装、millwright），安全侧交代了 OSHA 30/10 的人员结构，且明确列出自 40 余年经验里装过的集成商品牌（Rapistan/Dematic、Intelligrated、Hytrol、Diamond Phoenix）——这说明它熟悉主流输送设备的机械结构。但它没有任何机场行李项目证据。",
        todo="① 关键判定：是否有 baggage 或机场项目（当前为零，只有集成商系统安装经验）；② 若保留：索取 TN 执照编号与各州备案；③ OSHA 30 具体持证人数与 EMR 值；④ bonding capacity；⑤ 问是否愿接机场夜间天窗作业（其经验集中在配送中心停机窗口）。",
    ),
    reason="无机场行李项目证据，仅在配送中心/制造厂做集成商系统的安装维修",
    revive="若取得任一机场行李或货运项目记录，可回到候选池（执照与 OSHA 结构较规范）",
    sources=[
        dict(url="https://www.conveyorsystemsllc.com/faqs", title="Conveyor Systems, Inc. — FAQs（执照类别与 OSHA 结构）", publisher="Conveyor Systems, Inc.", kind="官网", grade="A",
             quote="Yes. We are licensed with classifications for Conveyors, Erection of Structural Steel, and Millwork. … Conveyor Systems has several employees with 30-Hour OSHA Certificates and all supervisors & foremen are required to receive a 10-Hour OSHA certificate"),
        dict(url="https://www.conveyorsystemsllc.com/faqs", title="同上：集成商系统经验（品牌清单）", publisher="Conveyor Systems, Inc.", kind="官网", grade="A",
             quote="With 40 + years of combined experience in the industry, we have installed, removed or repaired conveyor systems from most of the major conveyor manufacturing companies in the US as well as integrators and distributors (i.e. Rapistan/Dematic, Intelligrated, Hytrol, Diamond Phoenix)."),
        dict(url="https://www.conveyorsystemsllc.com/mission-vision", title="Conveyor Systems, Inc. — Mission & Vision（田纳西持牌、类别）", publisher="Conveyor Systems, Inc.", kind="官网", grade="A",
             quote="Conveyor Systems, Inc. is a licensed and insured contractor headquartered in the state of Tennessee with classifications for Conveyors, Erection of Structural Steel, and Millwright Work."),
    ],
)

V["SL110"] = dict(
    verdict="watch", watchlist=1, scores=(5, 5),
    facts=dict(
        founded_year=1937, employees=None, facility_sqft=None,
        industries="机场行李（BHS）、汽车、洁净室、仓储物流",
        role="BHS 全链条系统集成：设计、制造、安装、服务；含值机输送、安检、输送与三类转盘、早到行李存储（EBS/BTS/ASRS）、倾翻托盘分拣、AGV 式检查台（MIT）",
        certs="未披露；作为 OEM 持有自有产品合规文件（MIT 符合 TSA PGDS 7.0）",
        bhs_customers="全球 500+ 机场使用其系统；美国已知落地：底特律都会韦恩县机场（DTW，全美首个 MIT 采用机场）",
        summary="Daifuku Airport Technologies（美国主体 Daifuku Airport America Corporation）是全球 BHS 头部集成商，1937 年起家，官网称 500+ 机场在使用其系统，产品线从值机、安检、输送、三类转盘到早到行李存储与倾翻分拣全都有。美国落地证据：DTW 是全美第一个采用其 AGV 式检查台（MIT）的机场，且其北美公司仍在持续招聘机场运维与制造岗位（含 GA-Atlanta、IN-Hobart 工厂）。它的价值不在于「能不能装」，而在于它是同层竞争者——同时它的美国项目分包商名单是极有价值的线索。",
        todo="① 定位修正：作为系统集成商（竞合）跟踪，不作安装候选；② 高价值动作：梳理其在美项目所用安装分包商名单（这是本项目最稀缺的线索）；③ 记录 MIT 与倾翻分拣的技术参数作技术对标；④ 若走渠道，谈的是「其产能/地域空档的分包位」，不是 RFQ 报价。",
    ),
    reason="全球 BHS 系统集成商/OEM（竞合），本身即总包方，不作安装分包候选",
    revive="不解禁为供应商；但应作为「美国安装分包商线索源」持续跟踪",
    sources=[
        dict(url="https://www.daifuku.com/us/solution/list/baggagehandling/", title="Daifuku — Baggage Handling Systems（北美）", publisher="Daifuku Airport Technologies", kind="官网", grade="A",
             quote="Daifuku Airport Technologies is a leading global provider of end-to-end baggage handling solutions … More than 500 airports around the world depend on our leading-edge technology to engineer, manufacture, install, and service Baggage Handling Systems."),
        dict(url="https://www.daifuku.com/cn/daifuku-square/article/000941/", title="Daifuku — MIT 在美国机场落地（底特律 DTW 为首个采用机场）", publisher="Daifuku", kind="官网", grade="A",
             quote="One place the MIT system has been introduced is the Detroit Metropolitan Wayne County Airport in Michigan. … Detroit Metropolitan Wayne County Airport was the first US airport to adopt the MIT system."),
        dict(url="https://www.daifuku.com/us/careers/?lang=zh-CHS", title="Daifuku 北美主体与在美机构（含 Airport America、IN-Hobart 工厂）", publisher="Daifuku", kind="官网", grade="A",
             quote="Daifuku's group companies in North America include … Daifuku Airport America Corporation … We provide a total support team for our customers, ranging from consulting to after-sales services."),
    ],
)

V["SL112"] = dict(
    verdict="watch", watchlist=1, scores=(4, 3),
    facts=dict(
        founded_year=None, employees=None, facility_sqft=None,
        industries="机场运维（行李、设施、地面支持设备）",
        role="BHS 运维与总包管理：运行、监控、维护、升级、编程、改扩建的项目管理与总承包；明确「甄选并管理 OEM 与安装分包商」",
        certs="未披露",
        bhs_customers="未点名机场（自述自 1950 年代起服务航空支持领域，运维覆盖机场航站楼设施）",
        summary="Oshkosh AeroTech（原 JBT AeroTech 体系）是机场侧的运维与总包管理方，官网写得很清楚：它做 BHS 的运行、监控、维护、升级、编程，也做「从设计到移交」的集成管理，但**安装分包给第三方**——「Supplier Selection：我们甄选并管理领先的 OEM 与安装分包商」。所以它不是安装候选，而是甲方一侧的渠道：它手里有美国各机场的安装分包商名单。",
        todo="① 定位修正：作为甲方/总包渠道跟踪，不作安装候选；② 高价值动作：通过其项目招标或分包名录，反向获取美国机场实际安装分包商名单；③ 记录其运维覆盖的机场清单（用于判断哪些机场的改造窗口由其掌控）；④ 若走合作，谈的是「被其纳入分包名录」，不是 RFQ。",
    ),
    reason="角色为机场侧 BHS 运维与总包管理方，安装分包给第三方，本身不是安装承包商",
    revive="不解禁为供应商；应作为「安装分包商名录来源」跟踪",
    sources=[
        dict(url="https://oshkoshaerotech.com/products-and-services/airport-operations-maintenance-and-services/baggage-operations-monitoring-maintenance", title="Oshkosh AeroTech — 行李运维、监控与维护", publisher="Oshkosh AeroTech", kind="官网", grade="A",
             quote="We're committed to providing exceptional maintenance, operation, upgrade, and programming services for baggage conveyor, sortation, control, and operation systems."),
        dict(url="https://oshkoshaerotech.com/products-and-services/airport-operations-maintenance-and-services/baggage-operations-monitoring-maintenance", title="同上：明确甄选并管理安装分包商", publisher="Oshkosh AeroTech", kind="官网", grade="A",
             quote="Supplier Selection – We select and manage industry-leading OEMs and installation subcontractors to ensure your BHS operates efficiently and effectively on a consistent basis."),
    ],
)
