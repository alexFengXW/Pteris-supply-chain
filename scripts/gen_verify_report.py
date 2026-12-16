#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 verdicts.py + data/*.json 生成核实报告 docs/verification-2026-12-16.md（可复现）。"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verdicts as V  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "docs", "verification-2026-12-16.md")

fab = json.load(open(os.path.join(BASE, "data", "fabricators.json"), encoding="utf-8"))
ins = json.load(open(os.path.join(BASE, "data", "installers.json"), encoding="utf-8"))
recs = {r["id"]: r for r in fab["supplier_links"] + ins["supplier_links"]}
ORDER = ["SL002", "SL003", "SL004", "SL012", "SL013", "SL014", "SL015", "SL016",
         "SL101", "SL102", "SL104", "SL105", "SL106", "SL107", "SL108", "SL110", "SL112"]
CAND = [i for i in ORDER if V.V[i]["verdict"] == "candidate"]
WATCH = [i for i in ORDER if V.V[i]["verdict"] == "watch"]

L = []
w = L.append
w("# 待核实条目核实报告 · 2026-12-16\n")
w("> 对象：平台内原标注「待核实」的 **17 条**记录（品类 A 8 条、品类 B 9 条）。")
w("> 原则：只写有来源支撑的事实；拿不到的就写「未披露」，并把缺口留在记录的 `todo` 字段里。\n")

w("## 一、结论一览\n")
w("| 编号 | 公司 | 品类 | 核实判定 | 关键依据 | 证据强度 |")
w("|---|---|---|---|---|---|")
for sid in ORDER:
    r, v = recs[sid], V.V[sid]
    verdict = "**可入短名单**" if v["verdict"] == "candidate" else "观察名单（出局）"
    grade = "".join(sorted({s["grade"] for s in v["sources"]}))
    key = v["reason"] if v["verdict"] == "watch" else "门户/官网给出项目级或明确能力证据"
    w("| %s | %s | %s | %s | %s | %s |" % (
        sid, r["name"], "A 钣金" if r["vendor_category"] == "fabricator" else "B 安装",
        verdict, key, grade))
w("")
w("证据强度栏＝本条所用来源的等级集合：**A**＝供应商一手页面，**B**＝权威第三方（LinkedIn 官方公司页、"
  "PitchBook、行业媒体），**C**＝聚合数据库/名录（Thomasnet、LeadIQ、Prospeo 等，仅作交叉印证）。\n")
w("本轮结果：**新增 4 家进短名单**（%s），**13 家核实后进观察名单**（%s），池内「待核实」清零。\n"
  % ("、".join(recs[i]["name"] for i in CAND), "、".join(recs[i]["name"] for i in WATCH)))

w("## 二、核实口径\n")
w("原平台的「已核实」隐含一个更窄的含义：拿到项目级供方证据。这轮改成可审计的判定口径，三条互斥：\n")
w("1. **已核实**——判定该条能否过门槛的关键项都有来源支撑。结论可能是「过」，也可能是「不过」。")
w("2. **观察名单**——核实后明确不满足当期门槛：无垂直度、与 Pteris 竞合、或角色不符（如本身是总包方）。"
  "每条都写出局原因与复活条件，不静默丢弃。")
w("3. **待核实**——公开渠道仍拿不到判定关键项。**本轮结论中没有这一类。**\n")
w("配套改动：证据等级在页面与台账中保留四级（S/A/B/C），但「是否可入短名单」只看两条门槛分数 + 复核状态；"
  "证书与集成商关系仍只作加分项。\n")

for cat_name, cat in (("三、品类 A · 精密钣金加工商", "fabricator"), ("四、品类 B · BHS 安装承包商", "installer")):
    w("## %s\n" % cat_name)
    for sid in [i for i in ORDER if recs[i]["vendor_category"] == cat]:
        r, v = recs[sid], V.V[sid]
        w("### %s · %s（%s, %s）\n" % (sid, r["name"], r.get("city") or "未披露", r.get("state") or "未披露"))
        w("- **判定**：%s；门槛分数 垂直度 %d / 工序或实绩 %d" % (
            "可入短名单" if v["verdict"] == "candidate" else "观察名单（出局）",
            v["scores"][0], v["scores"][1]))
        if v["verdict"] == "watch":
            w("- **出局原因**：%s" % v["reason"])
            w("- **复活条件**：%s" % v["revive"])
        w("- **核实到的事实**：%s" % r.get("summary", "").replace("\n", " "))
        w("- **认证状态**：%s" % r.get("certs", "未披露"))
        w("- **仍缺的证**：%s" % r.get("todo", "").replace("\n", " "))
        w("- **证据**：")
        for s in v["sources"]:
            w("  - [%s] %s — %s｜%s" % (s["grade"], s["title"], s["publisher"], s["url"]))
            w("    > %s" % s["quote"])
        w("")

w("## 五、池内结构变化\n")
w("| 指标 | 核实前 | 核实后 |")
w("|---|---|---|")
w("| 记录总数 | 29 | 29 |")
w("| 可入短名单 | 11 | **15** |")
w("| 待核实 | 17 | **0** |")
w("| 观察名单 | 1 | **14** |")
w("| 来源台账 | 99 条 | **122 条** |")
w("| 覆盖州 | 16 | 16 |")
w("")
w("短名单新增的 4 家全部来自品类 B：IPC Lydon（20+ 点名机场项目）、Diversified Conveyors（交钥匙 BHS + 50 州执照）、"
  "CT Conveyor（专营 BHS 安装，2015 年起）、WyCo Services（麦卡伦首个 RFID 在线行李系统 + SLC 现场）。"
  "品类 A 的 8 条待核实全部落到观察名单——不是不查，而是查完之后确认它们都没有 BHS/分拣垂直证据。\n")

w("## 六、仍然拿不到的证（公开渠道上限）\n")
w("这轮把能公开查的都查了，以下四类在公开网络上确实不存在，只能靠 RFQ 或招标分包公示补：\n")
w("1. **拉丝（No.4 面）工序**：17 条里没有一家在官网披露拉丝设备或纹路口径。")
w("2. **膜厚检测记录与 WPS/PQR 覆盖清单**：属于受控文件，任何供应商都不会放到官网。")
w("3. **EMR 值、OSHA 30 持证人数、bonding capacity、州执照编号**：安装商侧依旧 0 家公开，"
  "连 IPC Lydon 这种点名 20 个机场项目的公司也只写「all 50 states 有执照或备案」。")
w("4. **供应商与 BHS 集成商的合同关系**：官网最多写到「客户里有 XX 行业」，写不到合同。\n")
w("另有两家官网被 Cloudflare 拦截（Starflex、W.M. Kelley），http/https 双协议均返回 403，"
  "本轮改用 LinkedIn 官方公司页、Thomasnet、LeadIQ、PitchBook 与海关数据交叉印证，并在其来源行的 "
  "`access_status` 标为 blocked、写明拦截原因。这两条的「一手官网原文」仍是缺口，接手的人用普通浏览器复核一次即可闭环。\n")

w("## 七、建议的下一步\n")
w("1. 对短名单 15 家按品类发差异化 RFQ：钣金侧重点问拉丝、膜厚、WPS/PQR；安装侧重点问 EMR、OSHA 30 人数、bonding、执照号。")
w("2. 对观察名单 14 家不必发 RFQ，只发一封「能力边界确认」邮件：一句话问「是否服务过分拣/行李/输送集成商」，"
  "回复「是」的直接复活，避免把询价精力摊到 29 家。")
w("3. 优先背调 IPC Lydon、Diversified Conveyors 两家：它们是本轮唯一具备「点名机场 + 分期不停航改造」证据的安装商。")
w("4. WyCo 要单独确认主体：PitchBook 记载其 2026-06-02 已被 Caljan 收购，投标资格与竞合限制需要书面澄清。\n")
w("---\n")
w("*本报告由 `scripts/gen_verify_report.py` 从 `scripts/verdicts.py` 与 `data/*.json` 生成，可复现；"
  "所有摘句为原文，未做改写。*")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("已生成 %s（%d 行）" % (OUT, len(L)))
