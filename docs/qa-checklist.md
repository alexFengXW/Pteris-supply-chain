# 交付前检查清单

按顺序过一遍，每项都要有明确结论（通过 / 已知问题 / 不适用）。

## 1. 数据

- [ ] `meta.asof` 与所有 `last_checked` 是本次更新日期
- [ ] 无 `example.com` 残留
- [ ] 每条记录 `source_ids` 都能在 `sources` 找到（`verify_site.py` 会报悬空引用）
- [ ] `vendor_category` 只有 `fabricator` / `installer`
- [ ] `capability_json` 按品类填对（A 填设备，B 填机场经验）
- [ ] 打分全部在 0–5 区间
- [ ] 观察名单（`watchlist=1`）都有 `reject_reason`；待核实候选不进观察名单
- [ ] `access_status` 非 ok 的来源都写了 `blocked_reason`

## 2. 管线

- [ ] `python scripts/merge_raw.py` 无悬空引用报错
- [ ] `python scripts/build_map.py` 的 `unlocated` 已解释（在本轮进了图注）
- [ ] `python scripts/from_sql.py --check` 返回 0
- [ ] `python scripts/verify_site.py --dir build/offline` 返回 `"ok": true`

## 3. 页面

- [ ] 首页能打开、无白屏、无 `{{占位符}}`
- [ ] KPI 数字与表格行数一致（29 / 29）
- [ ] 地图有点、点得开、信息卡有来源链接
- [ ] 品类筛选、证据筛选、工序筛选、关键词搜索均生效
- [ ] 导出 CSV 能在 Excel 打开且中文不乱码
- [ ] 1440 宽不横向溢出；1024 宽地图与表格仍可用

## 4. 离线包

- [ ] `build_offline.py` 生成 zip
- [ ] 解压后双击 `index.html` 能看到数据（断网可用）
- [ ] 图片、地图、表格、弹窗均正常

## 5. 交付

- [ ] README 的「现状」表与库内数字一致
- [ ] 已知缺口写进 README，不在页面上美化
- [ ] `db/*.sqlite3`、`build/`、`*.zip` 未入库
