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
    if chip.GetOrientationDegrees() != 90:
        raise SystemExit('Review U1 rotation before measuring pad clearance')
    holes = [p for p in chip.Pads() if p.GetDrillSize().x]
    pads = [p for p in chip.Pads() if p.GetNumber() and not p.GetDrillSize().x]
    pastes = [p.GetBoundingBox() for p in chip.Pads() if not p.GetNumber()]
    if (len(holes) != 6 or len(pastes) != 4 or
            any(p.GetNetname() != '/GND' or p.GetDrillSize().x != pcb.FromMM(.3) for p in holes)):
        raise SystemExit('Review U1 exposed pad ground holes')
    for p in holes:
        x, y = p.GetPosition()
        gap = min(math.hypot(max(0, r.GetLeft() - x, x - r.GetRight()),
                             max(0, r.GetTop() - y, y - r.GetBottom())) for r in pastes)
        if gap - pcb.FromMM(.15) < pcb.FromMM(.099):
            raise SystemExit('U1 paste window too close to a ground hole')
    if len(pads) != 41 or {int(p.GetNumber()) for p in pads} != set(range(1, 42)):
        raise SystemExit('Review RET0040A terminal numbering and exposed pad')
    tracks = [t for t in board.GetTracks()
              if not isinstance(t, pcb.PCB_VIA) and t.GetLayer() == pcb.F_Cu]
    gap = math.inf
    for pad in pads:
        i = int(pad.GetNumber())
        size = ((1.7, 4.5) if i == 41 else (.2, .45) if 15 <= i <= 20 or i >= 35 else (.45, .2))
        if (pad.GetShape() != (pcb.PAD_SHAPE_RECT if i == 41 else pcb.PAD_SHAPE_ROUNDRECT) or
                tuple(pad.GetSize()) != tuple(round(mm * 1_000_000) for mm in size)):
            raise SystemExit(f'Review RET0040A pad {i}')
        x, y = pad.GetPosition()
        sx, sy = reversed(pad.GetSize())  # U1 is mounted at 90 degrees
        for t in tracks:
            if t.GetNetCode() == pad.GetNetCode():
                continue
            u, v = t.GetStart()
            dx, dy = t.GetEnd().x - u, t.GetEnd().y - v
            # Minimize point-to-rectangle distance along the segment.
            def distance(k):
                return math.hypot(max(0, abs(u + k*dx - x) - sx/2),
                                  max(0, abs(v + k*dy - y) - sy/2))
            if distance(.5) > t.GetLength()/2 + pcb.FromMM(1):
                continue
            lo, hi = 0., 1.
            for _ in range(48):
                left, right = (2*lo + hi)/3, (lo + 2*hi)/3
                if distance(left) < distance(right):
                    hi = right
                else:
                    lo = left
            gap = min(gap, distance((lo + hi)/2) - t.GetWidth()/2)
    margin = chip.GetLocalSolderMaskMargin()
    if margin is None:
        margin = board.GetDesignSettings().m_SolderMaskExpansion
    opening_gap = gap - margin
    if round(gap) < pcb.FromMM(.10) or round(opening_gap) < pcb.FromMM(.09):
        raise SystemExit('U1 pad or mask opening too close to adjacent trace')
    print('U1 minimum copper / mask clearance (mm):', pcb.ToMM(round(gap)),
          pcb.ToMM(round(opening_gap)))


def main():
    board = pcb.LoadBoard(str(Path(__file__).resolve().parents[1] / 'duo/link-gate-duo.kicad_pcb'))
    check_fanout(board)
    planes = {z.GetLayer(): z.GetFilledPolysList(z.GetLayer())
              for z in board.Zones() if z.GetNetname() == '/GND'}
    # Solid plane contact just outside each U1 exposed-pad hole (0.275 mm pad radius).
    for hole in (p for p in board.FindFootprintByReference('U1').Pads() if p.GetDrillSize().x):
        x, y = hole.GetPosition()
        for layer in (pcb.In1_Cu, pcb.In2_Cu):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if not planes[layer].Contains(pcb.VECTOR2I(x + dx * pcb.FromMM(.33), y + dy * pcb.FromMM(.33))):
                    raise SystemExit('U1 ground hole is not connected to an inner plane')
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
            # D12 AUX vias have 0.275 mm radius and 0.20 mm plane clearance.
            # Allow 0.005 mm for the polygon approximation of the antipad.
            if kind != '_AUX' or not any(
                v.GetNetname() == name and math.dist((x, y), tuple(v.GetPosition())) <= pcb.FromMM(0.480)
                for v in vias
            ):
                unexpected[name] += 1
    print('Nets:', len(nets), 'samples:', dict(samples), 'off plane:', dict(holes))
    if len(nets) != 42 or unexpected:
        raise SystemExit(f'Check net coverage and unexpected gaps: {dict(unexpected)}')
    grounds = [tuple(v.GetPosition()) for v in vias if v.GetNetname() == '/GND']
    distance, loc = max((min(math.dist(tuple(v.GetPosition()), g) for g in grounds),
                         tuple(v.GetPosition())) for v in vias if '_AUX' in v.GetNetname() or '_ML' in v.GetNetname())
    print('Farthest ML/AUX via from nearest GND via (mm):', pcb.ToMM(round(distance)),
          'at', tuple(pcb.ToMM(i) for i in loc))


if __name__ == '__main__':
    main()
