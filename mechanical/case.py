# SPDX-License-Identifier: CERN-OHL-S-2.0
"""LGD-DP2 D12 fit prototype. PCB top is Z=0, front is negative Y. All units mm."""
from pathlib import Path
import re
import sys
import cadquery as cq
import trimesh

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "scripts"))
from check_duo_layout import board, case_geometry

_, mounts, marks = case_geometry()
T, = re.findall(r"\(general\s+\(thickness ([0-9.]+)\)", board)
T = float(T)
Z = -T - 5.5
WP = cq.Workplane


def box(x, y, w, d, low, high):
    return WP("XY").box(w, d, high-low).translate((x, -y, (low+high)/2))


def pin(x, y, r, low, high):
    return WP("XY").circle(r).extrude(high-low).translate((x, -y, low))


def outside(low, high):
    return box(33, 43, 71, 91, low, high).edges("|Z").fillet(4)


def clear(a, b, name):
    overlap = a.val().intersect(b.val()).Volume()
    if overlap > 1e-5:
        raise ValueError((name, overlap))


base = outside(Z, -T).edges("<Z").fillet(1.5).edges(">Z").chamfer(.25)
base = base.cut(box(33, 43, 67, 87, Z+2, 0).edges("|Z").fillet(1.15))
lid = outside(-T, 11.5).edges(">Z").fillet(1.5).edges("<Z").chamfer(.25)
lid = lid.cut(box(33, 43, 67, 87, -3, 9).edges("|Z").fillet(1.15))
pcb = box(33, 40, 66, 80, -T, 0)
# M2 x 12 from underneath, 1.65 mm pilot for tapping. Head sits in recess.
for x, y in mounts:
    pcb = pcb.cut(pin(x, y, 1.25, -3, 1))
    base = base.union(pin(x, y, 2.8, Z+1, -T))
    base = base.cut(pin(x, y, 1.2, Z-1, 0)).cut(pin(x, y, 2.25, Z-1, Z+2.2))
    lid = lid.union(pin(x, y, 2.35, 0, 10)).cut(pin(x, y, .825, -1, 8.7))

# Open-bottom port slots. Relieve the lower rim for the cable mould.
ports = []
for ref in ("J1", "J2", "J3", "J5"):
    x, y = marks[ref]
    if ref in ("J1", "J2"):
        opening = box(x, 0, 19.9, 8, -4, 8)
        ports.append(box(x, 6.33, 17.84, 14.7, 0, 6.6))
    elif ref == "J3":
        opening = box(0, y, 8, 21, -4, 8)
        ports.append(box(6.33, y, 14.7, 17.84, 0, 6.6))
    else:
        opening = box(0, y, 8, 14, -3, 5.6)
        ports.append(box(x, y, 7.35, 8.94, 0, 3.16))
    lid = lid.cut(opening)
    base = base.cut(opening)

# KF350 right-facing wire entry and a single screwdriver slot over three screws.
jx, jy = marks["J6"]
cy = jy + 3.5
lid = lid.cut(box(jx+4, cy, 7, 12.6, -3, 9.6))
lid = lid.cut(box(jx, cy, 8.2, 12.6, 8, 9.6))
lid = lid.cut(box(jx, cy, 4.6, 11.6, 8, 13).edges("|Z").fillet(1))
ports.extend([box(jx-.05, cy, 6.9, 11.4, 0, 8.8),
              box(53.5, 32, 7, 5, 0, 2)])
for i in range(3):
    y = jy + 3.5*i
    ports.append(pin(jx, y, 1.65, 8.8, 15))
    ports.append(box(jx+6, y, 5, 3, .5, 4.5))
# Side access for a recessed, tool-operated MSK12C02 slider.
sx, sy = marks["SW6"]
lid = lid.cut(box(sx+3, sy, 5, 5.8, -2, 3.2))
ports.extend([box(sx, sy, 2.8, 6.7, 0, 1.4),
              box(sx+2.2, sy, 1.6, 3.1, .1, 1.4)])
# Recessed functional legends. No font files are distributed.
# One shallow control recess. Keep the underside and flange stop at Z=9.
deck = 11.05
lid = lid.cut(box(33, 47.5, 60, 20, deck, 12).edges("|Z").fillet(9.95))

def legend(x, y, text, size, surface=11.5):
    return WP("XY").text(text, size, 1, font="Arial", combine=True).translate((x, -y, surface-.4))


for x, y, text, size in [(25.75, 8, "IN 1", 2.6), (47, 8, "IN 2", 2.6),
                         (53, 25.2, "RS-485", 2.3), (55, 28.5, "B -", 2),
                         (55, 32, "A +", 2), (55, 35.5, "COM", 2),
                         (57, 20.65, "120R", 2.4), (63, 17.6, "ON", 2.1),
                         (63, 23.2, "OFF", 2.1), (9, 29.25, "OUT", 3), (9, 68, "USB", 2.8),
                         (47, 64, "RST", 2.4), (47, 73, "BOOT", 2.4)]:
    lid = lid.cut(legend(x, y, text, size))
# Both service ports stop the tool on a solid slider behind a narrow bore.
# The roof retains the slider, the switch supports its lower tip.
service = {}
bore, slider, guide = 1.1, 2.7, 3.0
roof, face = 9.0, 8.4
# Worst straight ray across the bore, full downward stroke and radial play.
reach = bore + 2*bore*(roof - face + .35)/(11.5 - roof)
if reach + (guide - slider) >= slider:
    raise ValueError("Service tool can miss the plunger")
for ref, label in (("SW5", "reset"), ("SW4", "boot")):
    x, y = marks[ref]
    lid = lid.union(pin(x, y, 4.1, 3.4, 9.5))
    lid = lid.cut(pin(x, y, guide, 3, roof)).cut(pin(x, y, bore, 8, 13))
    body = pin(x, y, slider, 3.0, face)
    service[label] = body.union(pin(x, y, 1.45, 1.5, 3.2))
clear(service["reset"], service["boot"], "service plungers")
print("Service tool radial margin", round(slider - reach - (guide-slider), 3), "mm")

# Keep the supply rating on the underside and leave the rest blank.
rating = WP("XY").text("5V DC   1A MIN", 2.5, .6, font="Arial", combine=True)
base = base.cut(rating.rotate((0,0,0), (0,1,0), 180).translate((33, -69, Z+.4)))
parts = {"base": base}
for i, name in enumerate(("1", "2", "OFF"), 1):
    x, y = marks[f"SW{i}"]
    lid = lid.cut(pin(x, y, 3.85, 8, 13)).cut(legend(x, y+7.5, name, 2.8, deck))
    lid = lid.cut(pin(*marks[f"LED{i}"], 1.3, 8, 13))
    # Captive flange, nominal actuator at 1.50. No preload spring.
    cap = pin(x, y, 1.45, 1.5, 7.4).union(pin(x, y, 4.5, 7.2, 8.3))
    cap = cap.union(pin(x, y, 3.5, 8.1, deck + (-.2 if i == 3 else 1)))
    parts[f"key{i}"] = cap.edges(">Z").fillet(.45)
parts.update(service)
parts["lid"] = lid
for key, solid in parts.items():
    clear(solid, pcb, key+" PCB")
    for env in ports + [box(31, 75.55, 18, 20, 0, 3.5)]:
        clear(solid, env, key+" component")
    if key.startswith("key") or key in service:
        for dz in (-.35, -.30, -.05, 0, .05, .5):
            clear(solid.translate((0, 0, dz)), lid, key+" stroke")
clear(base, lid, "seam")

assembly = cq.Assembly(name="Link Gate Duo LGD-DP2 D12")
colors = {"base": (.045, .055, .065), "lid": (.82, .80, .74), "key3": (.92, .26, .075)}
for key, solid in parts.items():
    if len(solid.solids().vals()) != 1 or not solid.val().isValid():
        raise ValueError(key)
    assembly.add(solid, name=key, color=cq.Color(*colors.get(key, (.065, .085, .105))))
    # Each identical pair uses one STL and two assembly instances.
    if key in ("key2", "boot"):
        continue
    stem = {"key1": "button-input", "key3": "button-off", "reset": "button-service"}.get(key, key)
    path = ROOT / (stem + ".stl")
    # Put the flat outside face on the bed for the lid and keys.
    oriented = solid if key == "base" else solid.rotate((0,0,0), (1,0,0), 180)
    oriented = oriented.translate((0,0,-oriented.val().BoundingBox().zmin))
    cq.exporters.export(oriented, str(path), tolerance=.025, angularTolerance=.1)
    mesh = trimesh.load_mesh(path)
    if not mesh.is_volume:
        raise ValueError(key+" STL")
    print(key, mesh.extents, round(mesh.volume, 1), "mm3")
step = ROOT / "duo.step"
assembly.export(str(step))
# Normalize Open CASCADE line endings before validating the exported assembly.
step.write_bytes(b"".join(row.rstrip() + b"\n" for row in step.read_bytes().splitlines()))
loaded = cq.importers.importStep(str(ROOT / "duo.step"))
if len(loaded.solids().vals()) != 7 or not loaded.val().isValid():
    raise ValueError("STEP round trip")
print("STEP OK")
