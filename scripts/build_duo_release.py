#!/usr/bin/env python3
"""저장된 LGD-DP2 보드에서 1-up 패널과 JLCPCB 제출 자료를 만든다.

KiCad에 포함된 Python으로 실행한다. 원본 KiCad 파일은 읽기만 한다.
    <KiCad python3> scripts/build_duo_release.py production/<날짜>-<리비전>
"""
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from collections import Counter, OrderedDict
from pathlib import Path

import pcbnew as k

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "duo"
NAME = "link-gate-duo"
PANEL = NAME + "-panel"
REV = "D12"
OX, OY = 100.0, 55.0          # 보드 왼쪽 위의 KiCad 좌표
W, H = 66.0, 80.0
GAP = 2.0                     # 좌우 라우팅 틈
RAIL = 5.0
TOP_GAP, TOP_RAIL = 2.5, 5.0
BOT_GAP, BOT_RAIL = 7.5, 5.0  # U3 안테나 돌출부
X0, X1 = -GAP - RAIL, W + GAP + RAIL
Y0, Y1 = -TOP_GAP - TOP_RAIL, H + BOT_GAP + BOT_RAIL
PW, PH = X1 - X0, Y1 - Y0
TABS = {"L": (12.0, 44.0, 58.0), "R": (11.0, 44.0, 70.0)}
TAB = 5.0                     # 가장 좁은 곳의 탭 폭
BITES = [0.75 * i for i in range(-4, 5)]
FIDS = ((X0 + 3.85, Y0 + 3.85), (X0 + 3.85, Y1 - 3.85), (X1 - 3.85, Y1 - 3.85))
TOOLS = [(x, y) for x in (X0 + 2.5, X1 - 2.5) for y in (6.0, 74.0)]
FAB_CENTRE = {"J1", "J2", "J3", "J6", "U3"}
CU = ["F.Cu", "In1.Cu", "In2.Cu", "B.Cu"]
GERBER = CU + ["F.Mask", "B.Mask", "F.Paste", "F.Silkscreen", "B.Silkscreen", "Edge.Cuts"]
mm = k.ToMM


def pt(x, y):
    return k.VECTOR2I(k.FromMM(round(x + OX, 6)), k.FromMM(round(y + OY, 6)))


def cli(*args, ok=(0,)):
    r = subprocess.run(["kicad-cli", *map(str, args)], capture_output=True, text=True)
    if r.returncode not in ok:
        raise SystemExit(f"kicad-cli {args}: {r.stdout}{r.stderr}")
    return r


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def shape(b, a, z, mid=None, layer=k.Edge_Cuts, width=0.1):
    s = k.PCB_SHAPE(b)
    if mid:
        s.SetShape(k.SHAPE_T_ARC)
        s.SetArcGeometry(pt(*a), pt(*mid), pt(*z))
    else:
        s.SetShape(k.SHAPE_T_SEGMENT)
        s.SetStart(pt(*a))
        s.SetEnd(pt(*z))
    s.SetLayer(layer)
    s.SetWidth(k.FromMM(width))
    b.Add(s)


def path(b, start, steps):
    """steps의 각 항목은 (끝점) 또는 (끝점, 호의 중간점)."""
    a = start
    for end, *mid in steps:
        shape(b, a, end, mid[0] if mid else None)
        a = end
    assert a == start, "열린 외곽선"


def helper(b, ref, x, y, size, drill, layers):
    f = k.FOOTPRINT(b)
    f.SetReference(ref)
    f.SetValue("PANEL")
    f.Reference().SetVisible(False)
    f.Value().SetVisible(False)
    f.SetFPID(k.LIB_ID("", "PANEL_" + re.sub(r"\d", "", ref)))
    f.SetAttributes(k.FP_BOARD_ONLY | k.FP_EXCLUDE_FROM_BOM | k.FP_EXCLUDE_FROM_POS_FILES)
    f.SetAllowMissingCourtyard(True)
    f.SetPosition(pt(x, y))
    p = k.PAD(f)
    p.SetShape(k.PAD_SHAPE_CIRCLE)
    p.SetSize(k.VECTOR2I(k.FromMM(size), k.FromMM(size)))
    if drill:
        p.SetAttribute(k.PAD_ATTRIB_NPTH)
        p.SetDrillSize(p.GetSize())
        p.SetLayerSet(p.UnplatedHoleMask())
    else:
        p.SetAttribute(k.PAD_ATTRIB_SMD)
        s = k.LSET()
        for q in layers:
            s.AddLayer(q)
        p.SetLayerSet(s)
        p.SetLocalSolderMaskMargin(k.FromMM(0.5))
        p.SetLocalClearance(k.FromMM(0.5))
    p.SetPosition(pt(x, y))
    f.Add(p)
    b.Add(f)


def dim(b, a, z, off, label=None):
    d = k.PCB_DIM_ORTHOGONAL(b)
    d.SetLayer(k.Dwgs_User)
    d.SetStart(pt(*a))
    d.SetEnd(pt(*z))
    d.SetOrientation(0 if a[1] == z[1] or abs(a[0] - z[0]) > abs(a[1] - z[1]) else 1)
    d.SetHeight(k.FromMM(off))
    d.SetUnitsMode(k.DIM_UNITS_MODE_MM)
    d.SetUnitsFormat(k.DIM_UNITS_FORMAT_NO_SUFFIX)
    d.SetPrecision(k.DIM_PRECISION_X_XX)
    d.SetLineThickness(k.FromMM(0.12))
    d.SetTextSize(k.VECTOR2I(k.FromMM(1.3), k.FromMM(1.3)))
    d.SetTextThickness(k.FromMM(0.16))
    d.SetArrowLength(k.FromMM(1))
    if label:
        d.SetSuffix(label)
    d.Update()
    b.Add(d)


def text(b, s, x, y, layer, size=1.0, angle=0, left=False):
    t = k.PCB_TEXT(b)
    t.SetText(s)
    t.SetPosition(pt(x, y))
    t.SetLayer(layer)
    t.SetTextSize(k.VECTOR2I(k.FromMM(size), k.FromMM(size)))
    t.SetTextThickness(k.FromMM(max(0.15, size * 0.13)))
    t.SetTextAngleDegrees(angle)
    if left:
        t.SetHorizJustify(k.GR_TEXT_H_ALIGN_LEFT)
    b.Add(t)


def check_tabs(b):
    """탭 옆 코트야드, 돌출 부품과 틈을 확인하고 탭 주변 최소 거리를 돌려준다."""
    near = []
    env = [0, 0, W, H]
    for f in b.GetFootprints():
        if f.GetLayer() != k.F_Cu or f.GetReference() == "J4" or f.GetReference().startswith("TP"):
            continue
        r = f.GetCourtyard(k.F_CrtYd).BBox()
        q = (mm(r.GetLeft()) - OX, mm(r.GetTop()) - OY, mm(r.GetRight()) - OX, mm(r.GetBottom()) - OY)
        env = [min(env[0], q[0]), min(env[1], q[1]), max(env[2], q[2]), max(env[3], q[3])]
        for side, ys in TABS.items():
            for c in ys:
                dx = max(0, q[0]) if side == "L" else max(0, W - q[2])
                dy = max(0, q[1] - (c + 3.5), (c - 3.5) - q[3])
                d = (dx * dx + dy * dy) ** 0.5
                near.append((round(d, 2), f.GetReference(), f"{side}{c:g}"))
    assert min(near)[0] >= 1.0, min(near)
    slack = (GAP + env[0], TOP_GAP + env[1], W + GAP - env[2], H + BOT_GAP - env[3])
    assert min(slack) > 0.3, slack
    return sorted(near)[:6], [round(v, 2) for v in slack]


def make_panel(out):
    b = k.LoadBoard(str(SRC / (NAME + ".kicad_pcb")))
    near, slack = check_tabs(b)
    old = [d for d in b.GetDrawings() if d.GetLayer() == k.Edge_Cuts and d.GetShape() == k.SHAPE_T_SEGMENT]
    ends = {(round(mm(q.x) - OX, 4), round(mm(q.y) - OY, 4)) for d in old for q in (d.GetStart(), d.GetEnd())}
    assert len(old) == 4 and ends == {(0, 0), (W, 0), (0, H), (W, H)}, "보드 외곽이 66x80이 아니다"
    for d in old:
        b.Remove(d)

    path(b, (X0, Y0), [((X1, Y0),), ((X1, Y1),), ((X0, Y1),), ((X0, Y0),)])
    e, h, c = GAP / 2, TAB / 2, 0.7071067811865476
    L, R = TABS["L"], TABS["R"]
    q = 1 - c
    a, z, u, v = L[0] - h - e, R[0] - h - e, -TOP_GAP, H + BOT_GAP
    path(b, (0, a), [((-GAP, a), (-e, a + e)), ((-GAP, u + 1),), ((-GAP + 1, u), (-GAP + q, u + q)),
                     ((W + GAP - 1, u),), ((W + GAP, u + 1), (W + GAP - q, u + q)), ((W + GAP, z),),
                     ((W, z), (W + e, z + e)), ((W, 0),), ((0, 0),), ((0, a),)])
    a, z = L[-1] + h + e, R[-1] + h + e
    path(b, (0, a), [((-GAP, a), (-e, a - e)), ((-GAP, v - 1),), ((-GAP + 1, v), (-GAP + q, v - q)),
                     ((W + GAP - 1, v),), ((W + GAP, v - 1), (W + GAP - q, v - q)), ((W + GAP, z),),
                     ((W, z), (W + e, z - e)), ((W, H),), ((0, H),), ((0, a),)])
    for x, ys in ((-GAP, L), (W, R)):
        for lo, hi in zip(ys, ys[1:]):
            s, t = lo + h + e, hi - h - e
            path(b, (x, s), [((x + GAP, s), (x + e, s - e)), ((x + GAP, t),),
                             ((x, t), (x + e, t + e)), ((x, s),)])

    n = 0
    for x, ys in ((0.0, L), (W, R)):
        for c0 in ys:
            for dy in BITES:
                n += 1
                helper(b, f"MB{n}", x, c0 + dy, 0.5, True, ())
    for i, (x, y) in enumerate(TOOLS, 1):
        helper(b, f"TH{i}", x, y, 2.0, True, ())
    for i, (x, y) in enumerate(FIDS, 1):
        helper(b, f"FID{i}", x, y, 1.0, False, (k.F_Cu, k.F_Mask))

    text(b, "LGD-DP2 REV D12 / 1-UP PANEL", W / 2, Y0 + TOP_RAIL / 2, k.F_SilkS, 1.2)
    text(b, "BREAK LEFT AND RIGHT TABS ONLY", W / 2, Y1 - BOT_RAIL / 2, k.F_SilkS, 1.2)
    ds = b.GetDesignSettings()
    ds.SetAuxOrigin(pt(X0, Y1))
    ds.SetGridOrigin(pt(X0, Y1))

    D = k.Dwgs_User
    dim(b, (X0, Y0), (X1, Y0), -12)
    dim(b, (0, Y0), (W, Y0), -7)
    dim(b, (X0, Y0), (-GAP, Y0), -4)
    dim(b, (W, Y0), (W + GAP, Y0), -3)
    dim(b, (X0, Y0), (X0, Y1), -20)
    dim(b, (X0, 0), (X0, H), -14)
    dim(b, (X0, Y0), (X0, 0), -14)
    dim(b, (X0, H), (X0, Y1), -14)
    for c0 in L:
        dim(b, (X0, 0), (X0, c0), -4 - 3 * L.index(c0))
    for c0 in R:
        dim(b, (X1, 0), (X1, c0), 4 + 3 * R.index(c0))
    dim(b, (X1, Y0), (X1, -TOP_GAP), 14)
    dim(b, (X1, H + BOT_GAP), (X1, Y1), 14)
    for x, y in FIDS:
        for r in (0.5, 1.0):
            o = k.PCB_SHAPE(b)
            o.SetShape(k.SHAPE_T_CIRCLE)
            o.SetCenter(pt(x, y))
            o.SetEnd(pt(x + r, y))
            o.SetLayer(D)
            o.SetWidth(k.FromMM(0.1))
            b.Add(o)
    dim(b, (X0, Y1), (FIDS[1][0], Y1), 3)
    dim(b, (X1, FIDS[2][1]), (X1, Y1), 4)
    dim(b, (X0, 0), (X0, TOOLS[0][1]), -1.5)
    dim(b, (X1, 0), (X1, TOOLS[1][1]), 13)
    for i, s in enumerate((
            f"LGD-DP2 REV {REV}  1-UP PANEL  {PW:g} x {PH:g} mm   VIEW: TOP   UNITS: mm",
            "All four rails 5.00. Routed slots, 2.00 at left and right.",
            "6 tabs, 5.00 min / 7.00 at board edge. 9 NPTH 0.50 at 0.75 pitch per tab, centred on board edge.",
            "4 tooling NPTH 2.00, centres 2.50 from side edges. 3 fiducials: copper 1.00, mask opening 2.00, 3.85 from edges.",
            "NO V-CUT. NO TABS at top or bottom: J1/J2 and the U3 antenna overhang the board there.",
            "Keep tabs clear of J3, J5, J6 and SW6. Four 2.50 circles inside the board are routed mounting cut-outs.")):
        text(b, s, X0 - 12, Y1 + 8 + i * 2.6, D, 1.3, left=True)
    src = out / "source"
    src.mkdir(parents=True)
    for ext in (".kicad_pro", ".kicad_dru"):
        shutil.copy(SRC / (NAME + ext), src / (PANEL + ext))
    f = src / (PANEL + ".kicad_pcb")
    k.SaveBoard(str(f), b, True)
    # SaveBoard가 프로젝트 설정을 건드려도 원본 규칙 그대로 둔다.
    shutil.copy(SRC / (NAME + ".kicad_pro"), src / (PANEL + ".kicad_pro"))
    shutil.copy(SRC / "fp-lib-table", src)
    shutil.copytree(SRC / "Duo.pretty", src / "Duo.pretty")
    with tempfile.TemporaryDirectory() as t:
        cli("pcb", "drc", "--all-track-errors", "--severity-all", "--exit-code-violations",
            "-o", Path(t) / "drc.rpt", f)
    return f, near, slack


def fab_centre(f):
    bb = None
    for g in f.GraphicalItems():
        if g.GetLayer() == k.F_Fab and g.GetClass() == "PCB_SHAPE":
            r = g.GetBoundingBox()
            if bb is None:
                bb = r
            else:
                bb.Merge(r)
    return bb.GetCenter()


def assembly(b, out):
    with open(ROOT / "docs/duo/bom.csv", newline="") as fh:
        rows = [r for r in csv.DictReader(fh) if r["DNP"] != "DNP"]
    assert all(r["LCSC Part"] and r["MPN"] for r in rows)
    fps = {f.GetReference(): f for f in b.GetFootprints()}
    groups = OrderedDict()
    for r in rows:
        assert fps[r["Reference"]].GetValue() == r["Value"], r["Reference"]
        groups.setdefault(r["LCSC Part"], []).append(r)
    key = lambda s: (re.sub(r"\d", "", s), int(re.sub(r"\D", "", s)))
    up, doc = out / "upload", out / "documents"
    up.mkdir()
    doc.mkdir()
    with open(up / "BOM.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["Comment", "Designator", "Footprint", "Quantity", "LCSC Part #", "Manufacturer", "MPN"])
        for code, g in sorted(groups.items(), key=lambda i: min(key(r["Reference"]) for r in i[1])):
            refs = sorted((r["Reference"] for r in g), key=key)
            q = g[0]
            w.writerow([q["Value"], ",".join(refs), q["Footprint"].split(":")[1], len(refs), code,
                        q["Manufacturer"], q["MPN"]])
    ox, oy = OX + X0, OY + Y1
    pos = lambda v: (round(mm(v.x) - ox, 4) + 0.0, round(oy - mm(v.y), 4) + 0.0)
    cpl = open(up / "CPL.csv", "w", newline="", encoding="utf-8-sig")
    ref = open(doc / "placement-reference.csv", "w", newline="", encoding="utf-8-sig")
    c, p = csv.writer(cpl), csv.writer(ref)
    c.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
    p.writerow(["Ref", "LCSC", "MPN", "Package", "KiCad anchor X mm", "KiCad anchor Y mm", "CPL X mm", "CPL Y mm",
                "CCW deg", "Pin", "Pin X mm", "Pin Y mm", "Pin net"])
    for r in sorted(rows, key=lambda r: key(r["Reference"])):
        f = fps[r["Reference"]]
        assert f.GetLayer() == k.F_Cu
        x, y = pos(fab_centre(f) if r["Reference"] in FAB_CENTRE else f.GetPosition())
        a = round(f.GetOrientationDegrees() % 360, 3)
        c.writerow([r["Reference"], f"{x:.4f}mm", f"{y:.4f}mm", "Top", f"{a:g}"])
        pads = [q for q in f.Pads() if q.GetNumber() in ("1", "A1")]
        q = pads[0]
        p.writerow([r["Reference"], r["LCSC Part"], r["MPN"], r["Footprint"].split(":")[1], *pos(f.GetPosition()),
                    x, y, a, q.GetNumber(), *pos(q.GetPosition()), q.GetNetname()])
    cpl.close()
    ref.close()
    return len(rows), len(groups)


def zipped(target, files, base):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(files):
            i = zipfile.ZipInfo(str(f.relative_to(base)), (2026, 12, 27, 0, 0, 0))
            i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, f.read_bytes())


def main():
    out = Path(sys.argv[1]).resolve()
    if out.exists():
        raise SystemExit(f"이미 있는 폴더에는 쓰지 않는다: {out}")
    sources = [SRC / (NAME + e) for e in (".kicad_sch", ".kicad_pcb", ".kicad_pro", ".kicad_dru")]
    sources.append(ROOT / "docs/duo/bom.csv")
    before = {str(p.relative_to(ROOT)): sha(p) for p in sources}
    out.mkdir(parents=True)
    panel, near, slack = make_panel(out)
    b = k.LoadBoard(str(panel))
    parts, codes = assembly(b, out)
    g, doc = out / "gerbers", out / "documents"
    g.mkdir()
    cli("pcb", "export", "gerbers", "-o", g, "-l", ",".join(GERBER), "--subtract-soldermask",
        "--use-drill-file-origin", panel)
    for j in g.glob("*.gbrjob"):
        j.unlink()
    cli("pcb", "export", "drill", "-o", str(g) + "/", "--drill-origin", "plot", "--excellon-separate-th",
        "--generate-map", "--map-format", "pdf", panel)
    for m in g.glob("*.pdf"):
        m.rename(doc / m.name)
    pdf = lambda name, layers, *x: cli("pcb", "export", "pdf", "--mode-single", "--scale", "0", "--black-and-white",
                                       "-l", layers, *x, "-o", doc / name, panel)
    pdf("panel-drawing.pdf", "Edge.Cuts,Dwgs.User,F.Fab", "--exclude-refdes", "--exclude-value",
        "--drill-shape-opt", "2")
    pdf("assembly-top.pdf", "Edge.Cuts,F.Mask,F.Silkscreen,F.Fab", "--exclude-value",
        "--crossout-DNP-footprints-on-fab-layers")
    with tempfile.TemporaryDirectory() as t:
        s = Path(t) / "duo"
        shutil.copytree(SRC, s)
        cli("sch", "export", "pdf", "-o", doc / "schematic.pdf", s / (NAME + ".kicad_sch"))
    zipped(out / "upload" / f"LGD-DP2-{REV}-Panel-Gerber.zip", g.iterdir(), g)
    shutil.copy(ROOT / f"docs/duo/fabrication-request-{REV.lower()}.txt", doc / "fabrication-request.txt")
    shutil.copy(ROOT / f"docs/duo/impedance-{REV.lower()}.csv", doc / "impedance.csv")
    assert f"{parts} placements per panel, {codes} part numbers" in (doc / "fabrication-request.txt").read_text()
    assert f"{PW:g} x {PH:g} mm" in (doc / "fabrication-request.txt").read_text()
    after = {str(p.relative_to(ROOT)): sha(p) for p in sources}
    assert before == after, "원본이 바뀌었다"
    for j in (out / "source").glob("*.kicad_prl"):
        j.unlink()
    base = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    (out / "manifest.json").write_text(json.dumps({
        "revision": f"LGD-DP2 {REV}", "base_commit_uncommitted_changes": base, "kicad": k.Version(),
        "release": "quote and CAM review, not approved for production",
        "panel_mm": [PW, PH], "boards_per_panel": 1, "placements": parts, "bom_lines": codes,
        "origin": "panel lower left", "source_sha256": before}, indent=2) + "\n")
    (out / "README.md").write_text(f"""# LGD-DP2 {REV} · JLCPCB 제출 자료

**견적과 CAM 검토용이다. 생산 승인본이 아니다.** 보드 1장이 든 {PW:g}×{PH:g}mm 패널이며 실장 {parts}개, 품번 {codes}종이다.

- PCB 화면에는 upload/LGD-DP2-{REV}-Panel-Gerber.zip만 올린다.
- 조립 화면에는 upload/BOM.csv와 upload/CPL.csv를 함께 올린다. 수량은 패널 1장 기준이고 좌표 원점은 패널 왼쪽 아래다.
- documents의 fabrication-request.txt, impedance.csv, panel-drawing.pdf를 함께 전달한다.
- 제조사 배치도는 placement-reference.csv와 assembly-top.pdf로 대조한다. CPL 회전은 KiCad 기준이며 제조사 라이브러리 보정은 적용하지 않았다.
- source는 생성된 패널 원본이다. 직접 고치지 않고 scripts/build_duo_release.py로 다시 만든다.

주문 순서와 남은 조건은 저장소의 docs/duo/order-{REV.lower()}.md에 있다.
""")
    files = sorted(p for p in out.rglob("*") if p.is_file())
    (out / "SHA256SUMS").write_text("".join(f"{sha(p)}  {p.relative_to(out)}\n" for p in files))
    print(json.dumps({"panel": [PW, PH], "parts": parts, "codes": codes, "nearest_to_tab": near,
                      "slot_slack_LTRB": slack}, ensure_ascii=False))


if __name__ == "__main__":
    main()
