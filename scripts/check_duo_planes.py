#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Sample trace centerlines against saved inner GND fills with KiCad 10 pcbnew."""
import math
from collections import Counter
from pathlib import Path

import pcbnew as pcb


def check_fanout(board):
    """Check the actual F.Cu segments, including pad pairs omitted by DRC deduplication."""
    chip = board.FindFootprintByReference('U1')
    pads = list(chip.Pads())
    if len(pads) != 50 or chip.GetLocalSolderMaskMargin() != pcb.FromMM(.01):
        raise SystemExit('Review U1 ball count and mask expansion')
    tracks = [t for t in board.GetTracks()
              if not isinstance(t, pcb.PCB_VIA) and t.GetLayer() == pcb.F_Cu]
    gap = math.inf
    for pad in pads:
        if (pad.GetShape() != pcb.PAD_SHAPE_CIRCLE or pad.GetSize().x != pcb.FromMM(.22)
                or pad.GetSize().y != pcb.FromMM(.22)):
            raise SystemExit('Review U1 land geometry')
        x, y = pad.GetPosition()
        for t in tracks:
            if t.GetNetCode() == pad.GetNetCode():
                continue
            u, v = t.GetStart()
            dx, dy = t.GetEnd().x - u, t.GetEnd().y - v
            projection = ((x-u)*dx + (y-v)*dy) / max(1, dx*dx + dy*dy)
            fraction = min(1, max(0, projection))
            distance = math.hypot(x-u-fraction*dx, y-v-fraction*dy)
            gap = min(gap, distance - (pad.GetSize().x + t.GetWidth())/2)
    opening_gap = gap - chip.GetLocalSolderMaskMargin()
    if round(gap) < pcb.FromMM(.10) or round(opening_gap) < pcb.FromMM(.09):
        raise SystemExit('U1 pad or mask opening too close to adjacent trace')
    print('U1 minimum copper / mask clearance (mm):', pcb.ToMM(round(gap)),
          pcb.ToMM(round(opening_gap)))


def main():
    board = pcb.LoadBoard(str(Path(__file__).resolve().parents[1] / 'duo/link-gate-duo.kicad_pcb'))
    check_fanout(board)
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
