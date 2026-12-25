#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Sample trace centerlines against saved inner GND fills with KiCad 10 pcbnew."""
import math
from collections import Counter
from pathlib import Path

import pcbnew as pcb


def main():
    board = pcb.LoadBoard(str(Path(__file__).resolve().parents[1] / 'duo/link-gate-duo.kicad_pcb'))
    planes = {z.GetLayer(): z.GetFilledPolysList(z.GetLayer())
              for z in board.Zones() if z.GetNetname() == '/GND'}
    reference = {pcb.F_Cu: pcb.In1_Cu, pcb.B_Cu: pcb.In2_Cu}
    vias = [v for v in board.GetTracks() if isinstance(v, pcb.PCB_VIA)]
    samples, holes, unexpected = Counter(), Counter(), Counter()
    nets = set()
    for t in board.GetTracks():
        name = t.GetNetname()
        kind = next((k for k in ('_ML', '_AUX', 'USB_D') if k in name), None)
        if not kind or isinstance(t, pcb.PCB_VIA):
            continue
        nets.add(name)
        plane = planes[reference[t.GetLayer()]]
        a, b = t.GetStart(), t.GetEnd()
        steps = max(1, math.ceil(t.GetLength() / pcb.FromMM(0.025)))
        for j in range(steps + 1):
            x = round(a.x + (b.x - a.x) * j / steps)
            y = round(a.y + (b.y - a.y) * j / steps)
            samples[kind] += 1
            if plane.Contains(pcb.VECTOR2I(x, y)):
                continue
            holes[kind] += 1
            # D04 AUX vias have 0.275 mm radius and 0.20 mm plane clearance.
            # Allow 0.005 mm for the polygon approximation of the antipad.
            if kind != '_AUX' or not any(
                v.GetNetname() == name and math.dist((x, y), tuple(v.GetPosition())) <= pcb.FromMM(0.480)
                for v in vias
            ):
                unexpected[name] += 1
    print('Nets:', len(nets), 'samples:', dict(samples), 'off plane:', dict(holes))
    if len(nets) != 34 or unexpected:
        raise SystemExit(f'Check net coverage and unexpected gaps: {dict(unexpected)}')
    grounds = [tuple(v.GetPosition()) for v in vias if v.GetNetname() == '/GND']
    distance, loc = max((min(math.dist(tuple(v.GetPosition()), g) for g in grounds),
                         tuple(v.GetPosition())) for v in vias if '_AUX' in v.GetNetname())
    print('Farthest AUX via from nearest GND via (mm):', pcb.ToMM(round(distance)),
          'at', tuple(pcb.ToMM(i) for i in loc))


if __name__ == '__main__':
    main()
