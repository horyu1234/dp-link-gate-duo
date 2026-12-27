#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Check the D12 pin map, assembly table and ERC with KiCad 10."""
import csv
import json
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCH = ROOT / 'duo/link-gate-duo.kicad_sch'


def expected_pins():
    pins = {}

    def assign(ref, nets):
        for i, name in enumerate(nets.split(), 1):
            pins[f'{ref}.{i}'] = name

    # Passive paths cross P/N at both ends to preserve connector polarity.
    assign('U1', 'MUX_EN SEL_RC SEL_RC C_ML0_P C_ML0_N C_ML1_P C_ML1_N '
                 'C_ML2_P C_ML2_N C_ML3_P C_ML3_N A_HPD B_HPD C_HPD GND '
                 'C_AUX_P A_AUX_P GND B_AUX_P B_ML3_N B_ML3_P B_ML2_N B_ML2_P '
                 'B_ML1_N B_ML1_P B_ML0_N B_ML0_P A_ML3_N A_ML3_P A_ML2_N A_ML2_P '
                 'A_ML1_N A_ML1_P A_ML0_N A_ML0_P V3V3 GND B_AUX_N A_AUX_N C_AUX_N GND')
    assign('D40', 'VISO V3V3')
    assign('R40', 'VBIAS VISO')
    assign('R31', 'VBIAS GND')
    for lane in range(4):
        for offset, polarity in enumerate('PN'):
            assign(f'R{32 + 2 * lane + offset}', f'C_ML{lane}_{polarity} VBIAS')
            assign(f'C{18 + 2 * lane + offset}', f'MON_ML{lane}_{polarity} C_ML{lane}_{polarity}')
    assign('C17', 'VBIAS GND')
    for i, port in enumerate('ABC'):
        pairs = [f'{port}_ML{lane}_{pol}' for lane in range(4) for pol in 'PN']
        pairs += [f'{port}_AUX_P', f'{port}_AUX_N', f'{port}_HPD']
        hpd = 'MON_HPD' if port == 'C' else pairs[-1]
        data = pairs[:8] if i < 2 else ['MON_' + name[2:] for name in pairs[7::-1]]
        lanes = [f'{data[j]} GND {data[j+1]}' for j in range(0, 8, 2)]
        assign(f'J{i+1}', ' '.join(lanes) +
               f' {port}_CFG1 {port}_CFG2 {pairs[8]} GND {pairs[9]} {hpd} GND - GND GND GND GND')
        for j in range(2):
            assign(f'R{22+2*i+j}', f'{port}_CFG{j+1} GND')
        assign(f'D{i+2}', f'- - {pairs[8]} GND {pairs[9]}')
        assign(f'D{i+6}', hpd + ' GND')
    assign('U2', 'HPD_LED GND C_HPD MON_HPD')
    assign('R20', 'HPD_EN HPD_LED')
    for i in range(24):
        assign(f'D{9+i}', f'{("A", "B", "MON")[i//8]}_ML{i%8//2}_{"PN"[i%2]} GND')
    assign('U3', 'V3V3 EN LED1 LED2 LED_OFF KEY1 STRAP8 BOOT GND KEY2 MB_RX '
                 'OFF_IN USB_DM_M USB_DP_M HPD_EN STRAP2 SEL_B MUX_EN GND')
    assign('R29', 'V3V3 BUCK_FB')
    assign('R30', 'BUCK_FB GND')
    assign('C16', 'V3V3 BUCK_FB')
    assign('U4', 'BUCK_FB V5_SW V5_SW GND BUCK_SW BST')
    assign('R28', 'SEL_B SEL_RC')
    assign('C15', 'GND SEL_RC')
    assign('R21', 'KEY_OFF OFF_IN')
    assign('U6', 'V5 GND V5 SLEW - V5_SW')
    assign('C13', 'V5 GND')
    assign('C14', 'GND SLEW')
    for i, signal in enumerate('CC1 CC2 KEY1 KEY2 KEY_OFF BOOT EN'.split(), 33):
        assign(f'D{i}', signal + ' GND')
    assign('J4', 'V3V3 GND SEL_B MUX_EN')
    for side, cc in [('A', 'CC1'), ('B', 'CC2')]:
        for pin, net in zip([1, 4, 5, 6, 7, 8, 9, 12],
                            ['GND', 'VBUS', cc, 'USB_DP', 'USB_DM', '-', 'VBUS', 'GND']):
            pins[f'J5.{side}{pin}'] = net
    pins['J5.SH'] = 'GND'
    assign('D1', 'V5 GND')
    assign('D5', '- - USB_DP GND USB_DM')
    assign('L1', 'BUCK_SW V3V3')
    assign('F1', 'VBUS V5')
    for i, net in enumerate('V3V3 V3V3 V3V3 V3V3 EN - V5_SW V5_SW BST V3V3 V3V3'.split(), 1):
        if i == 6:  # retired U2 bypass
            continue
        assign(f'C{i}', net + (' BUCK_SW' if i == 9 else ' GND'))
    for i, net in enumerate('KEY1 KEY2 KEY_OFF BOOT EN'.split(), 1):
        assign(f'SW{i}', net + ' GND')
    for i, net in enumerate('AN1 AN2 AN_OFF'.split(), 1):
        assign(f'LED{i}', 'GND ' + net)
    for i, nets in enumerate([
        'SEL_RC GND', 'MUX_EN GND', 'EN V3V3', 'STRAP2 V3V3', 'STRAP8 V3V3',
        'BOOT V3V3', 'KEY1 V3V3', 'KEY2 V3V3', 'KEY_OFF V3V3', 'LED1 AN1',
        'LED2 AN2', 'LED_OFF AN_OFF', 'HPD_EN GND', 'CC1 GND', 'CC2 GND',
        'USB_DM USB_DM_M', 'USB_DP USB_DP_M'
    ], 1):
        assign(f'R{i}', nets)
    assign('U5', 'MB_RO GND EN STRAP8 GND RS_A RS_B V3V3')
    assign('C12', 'V3V3 GND')
    assign('R18', 'MB_RO MB_RX')
    assign('J6', 'RS_B RS_A GND')
    assign('SW6', '- RS_B RS_TERM')
    pins['SW6.SH'] = 'GND'
    assign('R19', 'RS_TERM RS_A')
    for i, net in enumerate("V5 GND EN HPD_EN MON_HPD A_HPD B_HPD STRAP8 MB_RX".split(), 1):
        assign(f"TP{i}", net)
    return pins


def verify(netlist):
    expected = expected_pins()
    nets = netlist.findall('./nets/net')
    for net in nets:
        name = net.attrib['name']
        nodes = net.findall('node')
        for node in nodes:
            pin = node.attrib['ref'] + '.' + node.attrib['pin']
            target = expected.pop(pin, None)
            if target == '-':
                if len(nodes) != 1 or 'no_connect' not in node.get('pintype', ''):
                    raise ValueError(f'{pin} must be explicitly NC')
            elif target is None or name != '/' + target:
                raise ValueError(f'{pin}: expected {target}, found {name}')
    if expected:
        raise ValueError(f'Missing pins: {expected}')
    with (ROOT / 'docs/duo/bom.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    parts = {row['Reference']: row for row in rows}
    if (parts['U1']['MPN'], parts['U1']['LCSC Part']) != ('TMUXHS4612IRETT', 'C44538837'):
        raise ValueError('Check D12 U1 sourcing and package')
    for ref in range(31, 41):
        row = parts[f'R{ref}']
        expected_part = ('1k', 'C21190', '0603WAF1001T5E') if ref in (31, 40) else (
            '10k', 'C473048', '0201WMF1002TEE')
        if (row['Value'], row['LCSC Part'], row['MPN']) != expected_part:
            raise ValueError(f'R{ref}: check common-port bias')
    for ref in range(18, 26):
        row = parts[f'C{ref}']
        if (row['Value'], row['LCSC Part'], row['MPN']) != ('220n', 'C76936', 'GRM033R61A224KE90D'):
            raise ValueError(f'C{ref}: check common-port coupling')
    if len(parts) != len(rows):
        raise ValueError('Duplicate BOM reference')
    for comp in netlist.findall('./components/comp'):
        ref = comp.attrib['ref']
        row = parts.pop(ref)
        fields = {v.get('name'): v.text or '' for v in comp.findall('fields/field')}
        dnp = comp.find("property[@name='dnp']") is not None
        if dnp != (ref == 'J4' or ref.startswith('TP')) or row['DNP'] != ('DNP' if dnp else '') or row['Qty'] != '1':
            raise ValueError(f'{ref}: assembly status')
        fields.update(Value=comp.findtext('value'), Footprint=comp.findtext('footprint'))
        for key in ('Value', 'Footprint', 'Manufacturer', 'MPN', 'LCSC Part'):
            if row[key] != fields.get(key, '') or (not row[key] and not dnp):
                raise ValueError(f'{ref}: {key}')
    if parts:
        raise ValueError(f'Extra BOM entries: {list(parts)}')
    print(f'{len(rows)} positions, {len(nets)} nets, {len(expected_pins())} pins checked')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as temp:
        xml, report = Path(temp) / 'root.xml', Path(temp) / 'erc.json'
        subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '--format', 'kicadxml',
                        '-o', xml, SCH], check=True)
        verify(ET.parse(xml))
        subprocess.run(['kicad-cli', 'sch', 'erc', '--format', 'json', '--severity-all',
                        '-o', report, SCH], check=True)
        erc = json.loads(report.read_text())
        for sheet in erc['sheets']:
            if sheet['violations']:
                raise SystemExit(sheet['violations'])
        print('ERC: no reported violations. Ignored tests:', erc.get('ignored_checks', []))
