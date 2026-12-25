#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""KiCad 10: netlist/BOM parity and planar pad-to-pad routing measurements."""
import argparse
import collections
import csv
import hashlib
import heapq
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET

import pcbnew as pcb

ROOT = Path(__file__).resolve().parents[1]
PATHS = [
    ('GPU J1-U1', '/AUX_GPU_', [('J1', '15', 'U1', '1'), ('J1', '17', 'U1', '2')]),
    ('GPU J1-K1 NC', '/AUX_GPU_', [('J1', '15', 'K1', '2'), ('J1', '17', 'K1', '9')]),
    ('GPU K1 NC-U1', '/AUX_GPU_', [('K1', '2', 'U1', '1'), ('K1', '9', 'U1', '2')]),
    ('OUTPUT U1-K1 NO', '/AUX_HPD_Switch/AUX_SW_OUT_', [('U1', '8', 'K1', '4'), ('U1', '7', 'K1', '7')]),
    ('MON K1 COM-J2', '/AUX_MON_', [('K1', '3', 'J2', '15'), ('K1', '8', 'J2', '17')]),
    ('MON J2-D1 branch', '/AUX_MON_', [('J2', '15', 'D1', '3'), ('J2', '17', 'D1', '5')]),
    ('USB A-U4', '/Power/USB_D', [('J3', 'A6', 'U4', '5'), ('J3', 'A7', 'U4', '6')]),
    ('USB B-U4', '/Power/USB_D', [('J3', 'B6', 'U4', '5'), ('J3', 'B7', 'U4', '6')]),
]


def xy(v):
    return [pcb.ToMM(v.x), pcb.ToMM(v.y)]


def extract(board):
    data = dict(pads=[], tracks=[], vias=[], footprints=[])
    for f in board.GetFootprints():
        data['footprints'].append(dict(ref=f.GetReference(), at=xy(f.GetPosition()),
            angle=f.GetOrientationDegrees(), layer=board.GetLayerName(f.GetLayer()),
            footprint=f.GetFPIDAsString(), value=f.GetValue(),
            fields={v.GetName(): v.GetText() for v in f.GetFields()}))
        for p in f.Pads():
            data['pads'].append(dict(ref=f.GetReference(), pin=p.GetNumber(),
                net=p.GetNetname().replace('{slash}', '/'), at=xy(p.GetPosition()),
                size=xy(p.GetSize()), angle=p.GetOrientationDegrees(),
                layers=[board.GetLayerName(l) for l in p.GetLayerSet().Seq()]))
    for t in board.GetTracks():
        common = dict(net=t.GetNetname().replace('{slash}', '/'), uuid=str(t.m_Uuid.AsString()))
        if isinstance(t, pcb.PCB_VIA):
            data['vias'].append(dict(common, at=xy(t.GetPosition()),
                size=pcb.ToMM(t.GetWidth(pcb.F_Cu)), drill=pcb.ToMM(t.GetDrillValue())))
        else:
            if isinstance(t, pcb.PCB_ARC):
                raise ValueError('Arc measurement is not implemented; use KiCad path lengths.')
            data['tracks'].append(dict(common, start=xy(t.GetStart()), end=xy(t.GetEnd()),
                layer=board.GetLayerName(t.GetLayer()), width=pcb.ToMM(t.GetWidth()),
                length=pcb.ToMM(t.GetLength()),
                group=t.GetParentGroup().GetName() if t.GetParentGroup() else None))
    return data


def point_on_segment(q, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    ll = dx*dx + dy*dy
    t = ((q[0]-a[0])*dx+(q[1]-a[1])*dy)/ll if ll else 0
    return t, math.dist(q[:2], [a[0]+t*dx, a[1]+t*dy])


def inside(q, pad):
    dx, dy = q[0]-pad['at'][0], q[1]-pad['at'][1]
    a = math.radians(pad['angle'])
    x, y = dx*math.cos(a)-dy*math.sin(a), dx*math.sin(a)+dy*math.cos(a)
    return abs(x) <= pad['size'][0]/2+1e-6 and abs(y) <= pad['size'][1]/2+1e-6


def graph(data, net):
    tracks = [t for t in data['tracks'] if t['net'] == net]
    vias = [v for v in data['vias'] if v['net'] == net]
    pads = [p for p in data['pads'] if p['net'] == net]
    points = set()
    adj = collections.defaultdict(list)

    def node(q, layer):
        return (round(q[0], 6), round(q[1], 6), layer)

    def edge(a, b, length, width=None, via=False):
        info = dict(length=length, width=width, via=via)
        adj[a].append((b, info))
        adj[b].append((a, info))

    for t in tracks:
        points.update(node(t[k], t['layer']) for k in ('start', 'end'))
    for v in vias:
        a, b = node(v['at'], 'F.Cu'), node(v['at'], 'B.Cu')
        points.update((a, b))
        edge(a, b, 0, via=True)
    for t in tracks:
        on = []
        for q in points:
            if q[2] == t['layer']:
                u, distance = point_on_segment(q, t['start'], t['end'])
                if -1e-6 <= u <= 1+1e-6 and distance < 2e-6:
                    on.append((u, q))
        on.sort()
        for (_, a), (_, b) in zip(on, on[1:]):
            edge(a, b, math.dist(a[:2], b[:2]), t['width'])
    # The routing grid may end within 0.025 mm of a via centre, inside its copper.
    for v in vias:
        for q in points:
            d = math.dist(q[:2], v['at'])
            if 1e-6 < d <= .026:
                edge(q, node(v['at'], q[2]), d)
    for p in pads:
        for q in points:
            if q[2] in p['layers'] and inside(q, p):
                edge((p['ref'], p['pin']), q, math.dist(p['at'], q[:2]))
    return adj


def path(adj, source, target):
    queue, best, previous, seq = [(0, 0, source)], {source: 0}, {}, 0
    while queue:
        distance, _, current = heapq.heappop(queue)
        if distance != best[current]:
            continue
        if current == target:
            steps, route = [], [current]
            while current != source:
                current, step = previous[current]
                steps.append(step)
                route.append(current)
            widths = [s['width'] for s in steps if s['width'] is not None]
            return dict(planar_mm=distance, vias=sum(s['via'] for s in steps),
                min_track_width_mm=min(widths) if widths else None, route=route[::-1])
        for next_node, step in adj[current]:
            length = distance + step['length']
            if length < best.get(next_node, float('inf')):
                best[next_node] = length
                previous[next_node] = (current, step)
                seq += 1
                heapq.heappush(queue, (length, seq, next_node))
    return None


def measure(data):
    result, graphs = {}, {}

    def route(net, a, b):
        if net not in graphs:
            graphs[net] = graph(data, net)
        return path(graphs[net], a, b)

    for name, prefix, endpoints in PATHS:
        sides = '+-' if name.startswith('USB') else 'PN'
        pair = {}
        for sign, (a, pin, b, pin2) in zip(sides, endpoints):
            pair[sign] = route(prefix+sign, (a, pin), (b, pin2))
        pair['skew_mm'] = (abs(pair[sides[0]]['planar_mm']-pair[sides[1]]['planar_mm'])
                           if all(pair.values()) else None)
        result[name] = pair
    for cap, pin in [('C9', '16'), ('C10', '4')]:
        p = next(p for p in data['pads'] if p['ref'] == 'U4' and p['pin'] == pin)
        c = next(p for p in data['pads'] if p['ref'] == cap and p['pin'] == '1')
        result[cap] = dict(straight_mm=math.dist(p['at'], c['at']),
                          path=route('+3V3', ('U4', pin), (cap, '1')))
    result['ESP supply'] = route('+3V3', ('C3', '1'), ('U3', '8'))
    sums = {}
    for t in data['tracks']:
        entry = sums.setdefault(t['net'], dict(total_track_mm=0, vias=0))
        entry['total_track_mm'] += t['length']
    for v in data['vias']:
        sums.setdefault(v['net'], dict(total_track_mm=0, vias=0))['vias'] += 1
    result['copper_sums_not_path_skew'] = sums
    result['coupled_spacing'] = coupled_spacing(data)
    return result


def coupled_spacing(data):
    result = []
    groups = {'ML coupled trunks': (.13, .15), 'AUX coupled trunks': (.13, .15),
              'USB coupled trunk': (.15, .17)}
    for group, (minimum, maximum) in groups.items():
        members = [t for t in data['tracks'] if t.get('group') == group]
        if not members:
            result.append(dict(group=group, error='No tagged coupled tracks'))
        for t in members:
            partner = t['net'][:-1]+{'P': 'N', 'N': 'P', '+': '-', '-': '+'}[t['net'][-1]]
            a, b = t['start'], t['end']
            dx, dy = b[0]-a[0], b[1]-a[1]
            ll = dx*dx+dy*dy
            gaps = []
            for other in members:
                if other['net'] != partner or other['layer'] != t['layer']:
                    continue
                c, d = other['start'], other['end']
                ox, oy = d[0]-c[0], d[1]-c[1]
                if abs(dx*oy-dy*ox) > 1e-5*math.sqrt(ll*(ox*ox+oy*oy)):
                    continue
                u, distance = point_on_segment(c, a, b)
                v, _ = point_on_segment(d, a, b)
                if min(max(u, v), 1)-max(min(u, v), 0) > 1e-6:
                    gaps.append(distance-(t['width']+other['width'])/2)
            gap = min(gaps) if gaps else None
            result.append(dict(group=group, uuid=t['uuid'], gap_mm=gap,
                minimum_mm=minimum, maximum_mm=maximum,
                error=None if gap is not None and minimum-2e-6 <= gap <= maximum+2e-6
                else 'Missing parallel partner or gap outside bounds'))
    return result


def validate(data, netlist, bom, metrics):
    errors, targets = [], []
    nets = {n.get('name'): {(p.get('ref'), p.get('pin')) for p in n.findall('node')}
            for n in netlist.findall('nets/net')}
    pin_net = {p: n for n, pins in nets.items() for p in pins}
    components = {c.get('ref'): c for c in netlist.findall('components/comp')}
    fps = {f['ref']: f for f in data['footprints']}
    if set(bom) != set(components):
        errors.append('BOM/component reference set mismatch')
    for ref, comp in components.items():
        fp = fps.get(ref)
        if not fp:
            errors.append(f'Missing footprint {ref}')
            continue
        fields = {f.get('name'): f.text for f in comp.findall('fields/field')}
        if comp.findtext('footprint') != fp['footprint'] or comp.findtext('value') != fp['value']:
            errors.append(f'{ref}: value/footprint mismatch')
        for field in ['Manufacturer', 'MPN', 'LCSC Part']:
            if not fields.get(field) == fp['fields'].get(field) == bom.get(ref, {}).get(field):
                errors.append(f'{ref}: {field} mismatch')
    pads = {(p['ref'], p['pin']) for p in data['pads'] if p['pin'] and p['ref'] in components}
    if pads != set(pin_net):
        errors.append('Numbered PCB pad/netlist pin set mismatch')
    for p in data['pads']:
        key = (p['ref'], p['pin'])
        if key in pin_net and pin_net[key] != p['net']:
            errors.append(f'{key}: PCB/netlist net mismatch')
    for a, b in [(1, 12), (3, 10), (4, 9), (6, 7), (7, 6), (9, 4), (10, 3), (12, 1), (13, 13), (14, 14), (19, 19)]:
        n = pin_net.get(('J1', str(a)))
        if nets.get(n) != {('J1', str(a)), ('J2', str(b))}:
            errors.append(f'DP mapping or unwanted branch: J1.{a} -> J2.{b}')
    for ref in ['J1', 'J2']:
        if fps[ref]['layer'] != 'F.Cu':
            errors.append(f'{ref} must be on Top')
        if nets.get(pin_net.get((ref, '20'))) != {(ref, '20')}:
            errors.append(f'{ref}.20 must be independently NC')
    if not pin_net.get(('U2', '3'), '').startswith('unconnected-'):
        errors.append('U2 NC must remain open')
    if pin_net.get(('U2', '5')) != '+5V_USB' or {'R3', 'R17'} & components.keys():
        errors.append('HPD supply or removed pull-down regression')
    for pin in ['4', '16']:
        if pin_net.get(('U4', pin)) != '+3V3':
            errors.append('CH340 VCC/V3 common 3.3V regression')
    for pin, net in [('1', '+3V3'), ('2', '+5V_USB'), ('3', '+5V_USB'), ('4', 'GND'),
                     ('5', '/Power/BUCK_SW'), ('6', '/Power/BUCK_BST')]:
        if pin_net.get(('U5', pin)) != net:
            errors.append(f'Buck pin {pin} mismatch')
    for cap in ['C9', 'C10']:
        value = metrics[cap]
        if not value['path'] or value['path']['planar_mm'] > 3 or value['straight_mm'] > 3:
            errors.append(f'{cap} local bypass exceeds 3 mm or is disconnected')
    errors.extend(f"{row['group']}: {row['error']} ({row.get('uuid')})"
                  for row in metrics['coupled_spacing'] if row['error'])
    supply = metrics['ESP supply']
    if not supply or supply['min_track_width_mm'] < .6-1e-6:
        errors.append('ESP supply path below 0.6 mm')
    for name, _, _ in PATHS:
        m = metrics[name]
        if m['skew_mm'] is None:
            errors.append(f'{name}: route not resolved; inspect copper topology')
            continue
        if not name.startswith('USB') and 'branch' not in name:
            if m['P']['vias'] != m['N']['vias']:
                errors.append(f'{name}: unequal layer transitions')
            if m['skew_mm'] > .127+1e-6:
                targets.append(f"{name}: {m['skew_mm']:.6f} mm exceeds 0.127 mm target")
    for net, values in metrics['copper_sums_not_path_skew'].items():
        if '/ML' in net and (values['vias'] or values['total_track_mm'] > 30):
            errors.append(f'{net}: main-link length/via constraint')
    return dict(errors=errors, target_deviations=targets, components=len(components),
                numbered_pins=len(pin_net), nets=len(nets),
                nc_nets=sum(n.startswith('unconnected-') for n in nets))


def reference_planes(board, data):
    zones = {layer: [z.GetFilledPolysList(layer) for z in board.Zones()
                    if z.IsOnLayer(layer) and z.GetNetname() == 'GND']
             for layer in [pcb.In1_Cu, pcb.In2_Cu]}
    counts, uncovered, returns = {}, [], []
    ground_vias = [v for v in data['vias'] if v['net'] == 'GND']
    for t in board.GetTracks():
        name = t.GetNetname()
        if not any(s in name for s in ['/ML', 'AUX_GPU', 'AUX_MON', 'AUX_SW_OUT', 'USB_D']):
            continue
        if isinstance(t, pcb.PCB_VIA):
            q = xy(t.GetPosition())
            nearest = min(ground_vias, key=lambda v: math.dist(q, v['at']))
            returns.append(dict(net=name, signal_via=q, ground_via=nearest['at'],
                                distance_mm=math.dist(q, nearest['at'])))
            continue
        layer = pcb.In1_Cu if t.GetLayer() == pcb.F_Cu else pcb.In2_Cu
        a, b = t.GetStart(), t.GetEnd()
        steps = max(2, math.ceil(pcb.ToMM(t.GetLength())/.1))
        count = counts.setdefault(name, dict(samples=0, covered=0))
        for i in range(steps+1):
            q = pcb.VECTOR2I(round(a.x+(b.x-a.x)*i/steps), round(a.y+(b.y-a.y)*i/steps))
            count['samples'] += 1
            if any(zone.Contains(q) for zone in zones[layer]):
                count['covered'] += 1
            else:
                own_vias = [v for v in data['vias'] if v['net'] == name]
                uncovered.append(dict(net=name, at=xy(q), layer=board.GetLayerName(layer),
                    nearest_signal_via_mm=min((math.dist(xy(q), v['at']) for v in own_vias), default=None)))
    return dict(scope='Centreline samples at <=0.1 mm; refill first. Via antipads remain uncovered. Not an impedance or return-current simulation.',
                counts=counts, uncovered=uncovered, nearest_ground_vias=returns)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--board', type=Path, default=ROOT/'dp-link-gate-hw.kicad_pcb')
    ap.add_argument('--netlist', type=Path, required=True, help='Fresh root kicadxml export')
    ap.add_argument('--bom', type=Path, default=ROOT/'docs/parts/lcsc-selection.csv')
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--measure-only', action='store_true', help='Measure an older board without current-design assertions')
    ap.add_argument('--strict-targets', action='store_true', help='Also fail on unresolved 0.127 mm AUX targets')
    args = ap.parse_args()
    board = pcb.LoadBoard(str(args.board))
    data = extract(board)
    metrics = measure(data)
    report = dict(measurement='Planar pad-centre paths; excludes via barrel and component internal delays. DRC is authoritative for connectivity.',
                  metrics=metrics, geometry=data, reference_planes=reference_planes(board, data),
                  hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in [args.board, args.netlist, args.bom]})
    if not args.measure_only:
        with args.bom.open(newline='') as f:
            bom = {r['Reference']: r for r in csv.DictReader(f)}
        report.update(validate(data, ET.parse(args.netlist).getroot(), bom, metrics))
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k not in ['geometry', 'metrics', 'hashes', 'reference_planes']}, ensure_ascii=False, indent=2))
    return bool(report.get('errors') or (args.strict_targets and report.get('target_deviations')))


if __name__ == '__main__':
    raise SystemExit(main())
