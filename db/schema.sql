-- 北美 BHS 供应商寻源平台 · 数据层 v2.0.0
-- SQL 是唯一事实来源；intel.json / supplier-map.json 是导出物，供静态站读取。
-- 双品类：fabricator（钣金加工商）/ installer（安装承包商）
-- 初始化：python scripts/to_sql.py        导出：python scripts/from_sql.py

PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS meta (
  key   TEXT PRIMARY KEY,
  value TEXT
);

CREATE TABLE IF NOT EXISTS sources (
  id             TEXT PRIMARY KEY,
  url            TEXT NOT NULL,
  title          TEXT,
  publisher      TEXT,
  kind           TEXT,
  grade          TEXT,
  category       TEXT,
  country_code   TEXT,
  priority       INTEGER DEFAULT 2,
  frequency_days INTEGER,
  active         INTEGER DEFAULT 1,
  access_status  TEXT DEFAULT 'ok',
  blocked_reason TEXT,
  first_seen     TEXT,
  last_checked   TEXT,
  last_change    TEXT,
  note           TEXT
);

CREATE TABLE IF NOT EXISTS supplier_links (
  id              TEXT PRIMARY KEY,
  name            TEXT NOT NULL,
  vendor_category TEXT NOT NULL,
  address         TEXT,
  city            TEXT,
  state           TEXT,
  hq_country      TEXT DEFAULT '美国',
  founded_year    INTEGER,
  employees       INTEGER,
  facility_sqft   INTEGER,
  revenue_range   TEXT,
  industries      TEXT,
  role            TEXT,
  summary         TEXT,
  certs           TEXT,
  bhs_customers   TEXT,
  capability_json TEXT,
  score_vertical  INTEGER,
  score_process   INTEGER,
  evidence_level  TEXT,
  todo            TEXT,
  watchlist       INTEGER DEFAULT 0,
  reject_reason   TEXT,
  revive_condition TEXT,
  source_url      TEXT,
  source_ids      TEXT,
  first_seen      TEXT,
  last_checked    TEXT
);

CREATE TABLE IF NOT EXISTS map_points (
  name       TEXT PRIMARY KEY,
  x          REAL,
  y          REAL,
  city       TEXT,
  city_cn    TEXT,
  state      TEXT,
  precision  TEXT,
  lat        REAL,
  lon        REAL,
  img        TEXT,
  img_note   TEXT,
  img_source TEXT,
  img_kind   TEXT,
  names      TEXT
);

CREATE TABLE IF NOT EXISTS rfq_items (
  id              TEXT PRIMARY KEY,
  vendor_category TEXT NOT NULL,
  seq             INTEGER,
  question        TEXT NOT NULL,
  why             TEXT,
  expected        TEXT
);

CREATE INDEX IF NOT EXISTS idx_sl_cat      ON supplier_links(vendor_category);
CREATE INDEX IF NOT EXISTS idx_sl_state    ON supplier_links(state);
CREATE INDEX IF NOT EXISTS idx_sl_evidence ON supplier_links(evidence_level);
CREATE INDEX IF NOT EXISTS idx_sl_watch    ON supplier_links(watchlist);

INSERT OR IGNORE INTO meta(key, value) VALUES
  ('asof', '2026-12-16'),
  ('method', '双品类能力寻源：品类 A 钣金加工商（行业垂直度 + 工序完整度）、品类 B 安装承包商（live airport 经验 + BHS 实绩）；证书只作加分，关系证据降为加分。'),
  ('version', '2.0.0');

INSERT OR IGNORE INTO rfq_items(id, vendor_category, seq, question, why, expected) VALUES
  ('RA01','fabricator',1,'请提供 WPS / PQR 清单，覆盖哪些材料与厚度组合？','规范 ≠ 认证，官网查不到属正常','PDF 清单 + 覆盖范围'),
  ('RA02','fabricator',2,'能否切 12mm 碳钢、6mm 不锈钢？实际切过多厚？','12mm 是设备能力分水岭','设备型号 + 实绩'),
  ('RA03','fabricator',3,'最近 12 个月膜厚检测记录（均值与标准差）？','喷塑质量看膜厚控制，不看有没有喷房','检测报告'),
  ('RA04','fabricator',4,'喷塑是自有还是外协？外协厂名、前处理工艺、盐雾报告？','美国 powder coating 是独立细分行业，外协是常态','厂名 + 工艺 + 报告'),
  ('RA05','fabricator',5,'拉丝纹路方向与目数？','美国厂默认 120-180 目，与国内习惯有差异','参数说明'),
  ('RA06','fabricator',6,'服务过哪些分拣 / 行李 / 输送行业客户？','行业垂直度权重最高','客户名单'),
  ('RA07','fabricator',7,'滚筒自制还是采购？','Φ160×1200 美国多数钣金厂不自制','自制/外协 + 厂名'),
  ('RB01','installer',1,'最近 3 个机场项目（机场名 + 年份 + 范围 + 合同额）？','BHS 安装实绩是硬门槛','项目清单'),
  ('RB02','installer',2,'是否有 live airport（不停航）施工经验？','机场施工与新建工厂是两种工程','是/否 + 案例'),
  ('RB03','installer',3,'OSHA 30 持证人数？EMR 值？','安全资质是安装商核心判据','数字'),
  ('RB04','installer',4,'能否为工人办理机场 badge？过往办理经验？','办不下通行证就进不了场','是/否 + 案例'),
  ('RB05','installer',5,'工会状态（union / open shop）？','决定用工与成本结构','union/open_shop'),
  ('RB06','installer',6,'州承包商执照编号？','合规前提','执照号'),
  ('RB07','installer',7,'bonding capacity（单项目最大保额）？','履约能力','USD 金额'),
  ('RB08','installer',8,'夜间 / 周末施工能力？','机场天窗期施工是常态','是/否 + 排班');
