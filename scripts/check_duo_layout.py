#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Check the saved KiCad 10 Duo board. Optional DXF uses mm, Y up."""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

board = (Path(__file__).resolve().parents[1] / "duo/link-gate-duo.kicad_pcb").read_text()


def blocks(kind):
    return re.findall(r"^\t\(" + kind + r"\b.*?^\t\)$", board, re.M | re.S)


def coords(block, field):
    return tuple(map(float, re.search(r"\(" + field + r" ([^)]+)\)", block)[1].split()))


def local(block, field):
    x, y, *_ = coords(block, field)
    return round(x - 100, 4), round(y - 55, 4)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def check_project():
    project = json.loads((Path(__file__).resolve().parents[1] /
                          "duo/link-gate-duo.kicad_pro").read_text())
    rules = project["board"]["design_settings"]["rules"]
    check(rules["min_track_width"] == .1 and rules["min_hole_clearance"] == .2,
          "D12 routing constraints changed")
    settings = project["net_settings"]
    classes = {item["name"]: item["clearance"] for item in settings["classes"]}
    check(classes == {"Default": .2, "Signal": .15, "Power": .15, "DP": .13},
          "D12 clearance classes changed")
    patterns = {item["pattern"]: item["netclass"] for item in settings["netclass_patterns"]}
    for name, keys in {
        "DP": "*ML?_?",
        "Power": "/V3V3 /V5 /V5_SW /VBUS /BUCK_SW",
        "Signal": "/GND /EN /BOOT /*AUX* /*HPD* /MUX_EN /VBIAS /VISO /SEL_B /SEL_RC /USB* /STRAP* /KEY* /LED* /AN* /CC* /BST /MB_* /RS_*",
    }.items():
        for key in keys.split():
            check(patterns.get(key) == name, f"Unexpected class for {key}")


def check_routes():
    length, vias = Counter(), Counter()
    check(not blocks("arc"), "Include arc lengths before using this report")
    for kind in ("segment", "via"):
        for item in blocks(kind):
            net = re.search(r'\(net "([^"]+)"', item)[1]
            if kind == "via":
                vias[net] += 1
            else:
                if "_ML" in net:
                    check('(layer "F.Cu")' in item, net)
                length[net] += math.dist(coords(item, "start"), coords(item, "end"))
    # C18-C25 split each common-port line into MON (J3 side) and C (U1 side).
    for group in ("A", "B", "C", "MON"):
        for pair in ("ML0", "ML1", "ML2", "ML3", "AUX"):
            if group == "MON" and pair == "AUX":
                continue
            name = f"/{group}_{pair}"
            nets = [name + suffix for suffix in ("_P", "_N")]
            p, n = (length[net] for net in nets)
            aux = pair == "AUX"
            check(min(p, n) > 0 and abs(p - n) <= 0.127, name)
            check(aux or max(p, n) <= 25, name)
            check(all(vias[net] == (2 if aux else 0) for net in nets), name)
            print(f"{name} P {p:.4f} N {n:.4f} delta {abs(p-n):.4f} mm")
    for lane in range(4):
        p, n = (length[f"/MON_ML{lane}_{pol}"] + length[f"/C_ML{lane}_{pol}"] for pol in "PN")
        check(max(p, n) <= 25 and abs(p - n) <= 0.127, f"J3 to U1 ML{lane}")
        print(f"J3 to U1 ML{lane} P {p:.4f} N {n:.4f} delta {abs(p-n):.4f} mm")


def case_geometry():
    parts = {re.search(r'\(property "Reference" "([^"]+)"', f)[1]: f
             for f in blocks("footprint")}
    check(len(parts) == 136, "component count")
    for ref in ["J4", *(f"TP{i}" for i in range(1, 10))]:
        count = 4 if ref == "J4" else 1
        check(parts[ref].count('(layers "B.Cu" "B.Mask")') == count
              and parts[ref].count('(pad "') == count and '(drill ' not in parts[ref], ref)
    for ref, pos, rot in (("J1", (25.75, 10.96), 180), ("J2", (47, 10.96), 180),
                          ("J3", (10.96, 29.25), -90), ("J5", (3.15, 68), -90)):
        check(local(parts[ref], "at") == pos and coords(parts[ref], "at")[2] == rot, ref)
    lines = [(local(g, "start"), local(g, "end")) for g in blocks("gr_line")
             if '(layer "Edge.Cuts")' in g]
    corners = [(0, 0), (66, 0), (66, 80), (0, 80)]
    check({frozenset(line) for line in lines} ==
          {frozenset(line) for line in zip(corners, corners[1:] + corners[:1])}, "outline")
    holes = {}
    for g in blocks("gr_circle"):
        if '(layer "Edge.Cuts")' in g:
            center = local(g, "center")
            holes[center] = math.dist(center, local(g, "end"))
    check(holes == {(x, y): 1.25 for x in (4, 62) for y in (4, 76)}, "mounts")
    markers = {ref: local(f, "at") for ref, f in parts.items()
               if ref.startswith(("SW", "LED")) or ref in ("J1", "J2", "J3", "J5", "J6")}
    check(markers["J6"] == (62.6, 28.5), "RS485 exit")
    for i, x in enumerate((13, 33, 53), 1):
        check(markers[f"SW{i}"] == (x, 46.5) and markers[f"LED{i}"] == (x, 40.5), "panel")
    for i in range(1, 6):
        switch = parts[f"SW{i}"]
        check('(footprint "Duo:TS-1187A-B-A-B"' in switch and
              len(coords(switch, "at")) == 2, f"SW{i} footprint or orientation")
        pads = re.findall(r'\(pad "([12])" smd rect(.*?)\n\t\t\)', switch, re.S)
        check({(pin, coords(pad, "at"), coords(pad, "size")) for pin, pad in pads} ==
              {(pin, (x, y), (1, .75)) for x in (-3, 3)
               for pin, y in [("1", -1.875), ("2", 1.875)]}, f"SW{i} contact rows")
    check(markers["SW4"] == (55, 73) and markers["SW5"] == (55, 64), "service")
    check(markers["SW6"] == (63.95, 20.65) and coords(parts["SW6"], "at")[2] == 90, "termination")
    return lines, holes, markers


def write_dxf(path, lines, holes, markers):
    data = ["0", "SECTION", "2", "HEADER", "9", "$INSUNITS", "70", "4",
            "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]

    def line(layer, x, y, u, v):
        data.extend([0, "LINE", 8, layer, 10, x, 20, 80-y, 11, u, 21, 80-v])

    for a, b in lines:
        line("BOARD", *a, *b)
    for (x, y), radius in sorted(holes.items()):
        data.extend([0, "CIRCLE", 8, "MOUNT", 10, x, 20, 80-y, 40, radius])
    for ref, (x, y) in sorted(markers.items()):
        line(ref, x-1, y, x+1, y)
        line(ref, x, y-1, x, y+1)
    data.extend([0, "ENDSEC", 0, "EOF"])
    path.write_bytes(("\n".join(map(str, data)) + "\n").encode("ascii"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dxf", type=Path)
    args = parser.parse_args()
    check_project()
    check_routes()
    geometry = case_geometry()
    if args.dxf:
        write_dxf(args.dxf, *geometry)
