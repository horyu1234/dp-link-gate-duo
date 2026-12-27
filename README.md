# Link Gate Duo

[한국어](README_ko.md) · [Duo design guide (Korean)](docs/README.md) · [Current 1:1 board](#how-it-works) · [Experiment notes and DP test plan (Korean)](docs/link-control.md)

**Two PCs share one DisplayPort monitor.** Select PC 1 and the monitor should disappear from PC 2’s active display list just as it would if you unplugged the cable. Press OFF to disconnect both PCs.

| Enclosure | Base engraving |
|:---:|:---:|
| ![Enclosure](docs/duo/enclosure.png) | ![Base engraving](docs/duo/enclosure-bottom.png) |
| **PCB front** | **PCB back** |
| ![PCB front](docs/duo/pcb-top.png) | ![PCB back](docs/duo/pcb-bottom.png) |

LGD-DP2 REV D06 · CAD renders of the enclosure and bare PCB / 케이스와 부품 실장 전 PCB의 설계 렌더링

> [D12 changes and verification](docs/duo/revision-d12.md) · Adds AC-coupling capacitors on the monitor side, ground holes under U1 and the 3313 stackup. The assembly panel and manufacturing files are ready for quotation. Production approval is on hold pending manufacturer review. [Final pre-order review (Korean)](docs/duo/order-d12.md)
>
> **Link Gate Duo · LGD-DP2 · REV D12 · [KiCad schematic](duo/link-gate-duo.kicad_sch)** — 2:1 DP switch, separate HPD gate, ESP32-C3 and USB-C power/programming. See [wiring](docs/duo/wiring.md), [candidate BOM](docs/duo/bom.csv) and [footprint checks](docs/duo/footprints.md). The [routed four-layer PCB](duo/link-gate-duo.kicad_pcb) passed [static checks](docs/duo/pcb.md). Fabrication review and hardware testing are pending. Firmware is not included. The root project and order history cover the older 1:1 board.

The 66 × 80 mm board includes a [non-isolated RS-485 screw terminal](docs/duo/control-options.md) and a switchable 120 Ω terminator. Set SW6 to ON only at a bus end without another terminator. Modbus RTU firmware is pending. Both DP inputs face the rear. The monitor output faces left. See the [case STEP and STL files](mechanical/README.md), [enclosure drawing](docs/duo/enclosure.dxf) and [mandatory 4K60 tests](docs/duo/validation.md). 4K60 remains unverified.

DisplayPort is a trademark of VESA. Link Gate Duo is an independent project and has not been certified or endorsed by VESA.

## Target behavior

```text
PC 1 ───── IN 1 ──┐
                  ├── 2:1 DP MUX ── OUT ── Monitor
PC 2 ───── IN 2 ──┘        │
                          MCU
                    [1] [2] [OFF]
```

| Button | PC 1 | PC 2 |
|---|---|---|
| 1 | Connected | Disconnected |
| 2 | Disconnected | Connected |
| OFF | Disconnected | Disconnected |

**Hard disconnect** means opening all four Main Link pairs, both AUX lines and HPD on each inactive input. Ground and shield remain shared. The selected PC reads the monitor’s EDID directly, without emulation.

Each change passes through OFF before the new input connects. Both inputs should also stay disconnected during power loss, startup and MCU reset. The current 1:1 board bypasses its switches through relays when unpowered, so testing this behavior requires new hardware.

## Design candidates and validation plan

1. **Establish what triggers removal.** Use the [HDMI observations and DP test plan](docs/link-control.md) to compare opening HPD alone with blocking both HPD and AUX on the 1:1 board. Compare active displays and desktop layout against a physical unplug on Windows and macOS.
2. **Verify isolation.** D12 retains the AQY212GS PhotoMOS on the shared HPD path. Check leakage, backfeed and transient reconnections with MUX_EN low and again with power removed. Confirm U1 power-off limits with TI before connecting external sources.
3. **Test both signal paths.** Target USB-C 5V power, a four-layer PCB and JLCPCB assembly. Verify DP 1.4 HBR3 negotiation at 8.1Gbps per lane across four lanes on each input. Check resolution, refresh rate, HDR and VRR recovery after repeated switching.
4. **Add controls.** Test the three selection and OFF controls and status LEDs wired to the ESP32-C3. Keep local switching available without Wi-Fi, then add MQTT, a REST API and Home Assistant integration.

---

## Current hardware · DP Link Gate 1:1

> **v1.1-dev · Hardware untested.** Schematic and PCB revised with LCSC-stocked parts. DP 1.4 HBR3 (8.1Gbps/lane) is the target, not a verified capability. This is not a manufacturing release. See the [revision and remaining gates](docs/revision-v1.1.md).

> **2026-09-20 update:** both DP connectors are on Top, with the required two-cable crossover retained. CH340C bypass placement and AUX routing were improved; an AP63203 buck replaces the LDO. Use a **separate regulated 5V DC supply rated for at least 1A**. See the [results and remaining gates](docs/revision-v1.1.md#f10-top-buck).

## How it works

```text
GPU ── DP cable ── J1 [DP Link Gate] J2 ── DP cable ── Monitor
                            │
                         J3 USB-C
                     power + USB-UART
```

- **Main link:** four differential pairs, eight signal lines, with J1↔J2 pins 1↔12, 3↔10, 4↔9 and 6↔7.
- **AUX:** U1 TS3USB221A, controlled by ESP GPIO5.
- **HPD:** U2 TS5A3160, controlled by ESP GPIO4; when blocking, it leaves GPU-side HPD open. U2 runs from 5V and its NC pin is unconnected.
- **Unpowered bypass:** with no USB power, the design routes AUX and HPD straight through the NC contacts of relays K1/K2.
- **Power:** use a separate regulated 5V DC / 1A minimum supply through USB-C; AP63203 derives 3.3V. Pin 20 is NC on both connectors.

The table below is the design intent once power and the relay paths have settled. Actual monitor detection and power-transition behaviour are subject to separate testing.

| State | AUX | GPU-side HPD |
|---|---|---|
| No USB power | bypassed through the relay NC path | bypassed through the relay NC path |
| USB power present, control GPIOs not driven | connected by pull-down | open |
| Connect control | GPIO5=LOW, connected | GPIO4=HIGH, monitor signal passed through |
| Disconnect control | GPIO5=HIGH, blocked | GPIO4=LOW, open |

**Legacy 1:1 board · Signal and power paths · 기존 1:1 보드 · 신호 및 전원 경로**

![Legacy 1:1 board · Signal and power paths · 기존 1:1 보드 · 신호 및 전원 경로](docs/block-diagram.svg)

## Main blocks

| Block | Parts / role |
|---|---|
| DP in/out | J1 = GPU side, J2 = monitor side; both Top, opposite board edges |
| AUX·HPD switches | TS3USB221A, TS5A3160 |
| Bypass relays | TQ2SA-5V × 2 |
| MCU | ESP-12F / ESP8266 |
| USB-UART | CH340C (3.3V) |
| 3.3V supply | AP63203WU-7 + 4.7µH |
| Controls & indicators | BOOT·RESET·USER buttons, power / GPIO2 / GPIO12 LEDs |

The saved KiCad appearance is black solder mask with white silkscreen. The planned prototype order below specifies **green solder mask / white silkscreen**, superseding the earlier black-mask ordering instruction for this batch. Product and control labels are on the front and credits on the back. RESET is the label for SW2's existing EN control. See [appearance and silkscreen](docs/03-pcb-placement.md#5-외관과-실크).

Link control over USB-UART, WiFi and the USER button is left to firmware. The full list of part values, assigned symbols and footprints is in the [wiring document](docs/wiring.md#components).

## Opening it in KiCad

The project is in KiCad 10 format; the document cross-check was done with KiCad CLI 10.0.6.

1. Open [dp-link-gate-hw.kicad_pro](dp-link-gate-hw.kicad_pro).
2. From the [root schematic](dp-link-gate-hw.kicad_sch), navigate into the Power, DP_Passthrough, AUX_HPD_Switch, MCU and Buttons sheets.
3. Open the [PCB](dp-link-gate-hw.kicad_pcb) to review placement and routing.

Use KiCad 10 and its standard libraries. The public snapshot includes embedded symbols and footprints but omits standalone local libraries, 3D models, manufacturing archives and cost variants. Before updating a library or substituting a footprint, read the [part and library check guide](docs/build/lcsc-import.md) and compare pin and pad numbers.

## Verification status

The latest 2026-09-20 revision contains 54 components. ERC has 0 errors/warnings; refilled PCB DRC has 0 errors, 2 visible AUX skew-target warnings, 0 unconnected items and 0 schematic-parity differences. An identical schematic copy passed GUI open/save/close/reopen without a recovery alert or netlist changes. Hardware tests remain pending. See the [precision review](docs/schematic-review.md#precision-review-20260920) for scope, ignored checks and measurements.

See the [revision record](docs/revision-v1.1.md) for final PCB checks and the [LCSC selection CSV](docs/parts/lcsc-selection.csv) for stock snapshots. JLCPCB relay sourcing, supply/thermal limits, mechanical review and HBR3 channel testing remain open. No firmware or bench validation is included. See the [power budget](docs/power-budget.md), [DP pin mapping](docs/dp-port-mapping.md) and [bench acceptance plan](docs/bench-validation.md).

## Planned JLCPCB prototype order — 2026-09-20


| Order field | Supplied selection |
|---|---|
| Gerber file | `dp-link-gate-hw-production_Y27` |
| Product / designs / delivery | Industrial/Consumer electronics; 1 design; Single PCB |
| Quantity / dimensions | 10; 80 × 45 mm |
| Base material / material type | FR-4 / TG135 |
| Layers / nominal thickness | 4 / 1.6 mm |
| Specify stackup | Yes — **JLC04161H-7628** |
| Impedance control | **±10% (±5Ω if value ≤50Ω)** |
| Layer sequence | Blank in supplied order detail; confirm the sequence below |
| Outer / inner copper weight | 1 oz / 0.5 oz |
| PCB color / silkscreen | **Green / White** |
| Surface finish | **HASL (with lead)**; ENIG recommendation below is not yet a selected change |
| Via covering / plating method | Plugged / Not Specified |
| Minimum via hole size / diameter | 0.3 mm / (0.4 / 0.45 mm), as quoted |
| Electrical test | Flying Probe Fully Test |
| Appearance / outline tolerance | IPC Class 2 Standard / ±0.2 mm (Regular) |
| Confirm production file | **Yes** |
| PCB mark / silkscreen technology | Remove Mark / Ink-jet Printing Silkscreen |
| Gold fingers / castellated holes / press-fit hole | No / No / No |
| Edge plating / blind slot / countersink hole / backdrill | No / No / No / No |
| Deburring or edge rounding / UL marking | No / No |
| 4-wire Kelvin test / inspection report | No / No |
| Paper between PCBs / humidity indicator card | No / No |
| Package box / shortage preference | With JLCPCB logo / Require Full Quantity |
| Quoted build time / weight | 3–4 days / 0.24 kg; supplied quote values, not delivery guarantees |

### Impedance and layer instructions

The copper sequence must be **L1 F.Cu → L2 In1.Cu (GND) → L3 In2.Cu (GND) → L4 B.Cu**. The saved copper/dielectric thicknesses match the published [JLC04161H-7628 stackup](https://jlcpcb.com/impedance): 0.035 / 0.2104 / 0.0152 / 1.065 / 0.0152 / 0.2104 / 0.035 mm. KiCad's nominal board thickness is 1.6062 mm. See the [stackup document](docs/02-pcb-stackup.md) for the saved material parameters.

Supply the following **differential** impedance targets with the Gerbers. The tolerance selection alone does not specify a target or identify controlled traces.

| Circuit / nets | Target and tolerance | Signal layer / reference | Current routed width / pair gap |
|---|---|---|---|
| DP main link: `/DP_Passthrough/ML0_P/N` through `ML3_P/N` | **100Ω ±10%** (90–110Ω) | F.Cu / In1.Cu GND | 0.1552 / 0.13 mm |
| AUX: `/AUX_GPU_P/N`, `/AUX_MON_P/N`, `/AUX_HPD_Switch/AUX_SW_OUT_P/N` | **100Ω ±10%** (90–110Ω) | F.Cu / In1.Cu; B.Cu / In2.Cu where routed | 0.1552 / 0.13 mm in coupled runs |
| USB: `/Power/USB_D+`, `/Power/USB_D-` | **90Ω ±10%** (81–99Ω) | F.Cu / In1.Cu; B.Cu / In2.Cu where routed | 0.20 / 0.15 mm in coupled runs |

Widths and gaps describe the current design, not a new impedance calculation or measurement. Ask JLCPCB to confirm them against the actual laminate, finished copper, solder mask and nearby ground copper, and return any proposed CAM width changes for review. The targets apply to controlled trace sections; relay contacts, ICs, pads, vias and branch stubs are not uniform transmission lines. Confirm coupon/TDR test coverage and report availability separately; the generic `Inspection Report: No` selection does not establish either. Flying-probe continuity testing does not validate impedance or an HBR3 link.

### Fabrication assessment

**A 10-board validation prototype is reasonable after the following CAM and assembly checks. The supplied option list alone is not sufficient for unconditional production approval.** The selected stackup, copper weights, dimensions and 0.3 mm via-hole option agree with the current design. Green/White is the intended appearance for this batch.

1. **Confirm the laminate and impedance targets.** TG135 is recorded as selected. JLCPCB's [material guidance](https://jlcpcb.com/blog/glass-transition-temperature) identifies NP-155F/TG155 among its calculator material assumptions. Have JLCPCB calculate/confirm 100Ω and 90Ω for the actual TG135 material, or agree a material change and recalculate. TG135 is not automatically a failure, and selecting TG155 alone would not prove impedance compliance.
2. **Prefer ENIG for assembly.** U1 is a 0.5 mm-pitch UQFN, and D1 has closely spaced pads. [JLCPCB's finish guidance](https://jlcpcb.com/help/article/jlcpcb-surface-finish) identifies HASL's uneven pad coating as a limitation for fine-pitch assembly. ENIG is recommended for pad flatness; if retaining the quoted leaded HASL, obtain assembly DFM acceptance for these footprints. This is an assembly-yield concern, not proof that HASL cannot function.
3. **Resolve the DP connector fit and PCBA details.** J1/J2's drawing specifies a 1.60±0.05 mm PCB; nominal 1.6 mm does not guarantee that tolerance. Confirm finished thickness, shield slots and shield-pin soldering with the assembler as described in [F11](docs/schematic-review.md#precision-review-20260920). For PCBA, also confirm the current 54-part BOM/CPL, rotations and relay sourcing; the supplied PCB order details do not include assembly approval.
4. **Approve the actual current output.** Keep `Confirm Production file: Yes`. Check the uploaded archive and returned production files against the current PCB, including all four copper layers, mask, paste, outline and plated/non-plated drills. The `_Y27` filename has not been verified against the design.

The two AUX skew warnings remain disclosed prototype test items; ordering impedance control does not correct them. After assembly, execute the [bench acceptance plan](docs/bench-validation.md), including power/thermal behaviour, USB download, AUX/HPD transitions and HBR3 with both cables. Firmware is still required: the powered default leaves GPU-side HPD open. These bench tests determine supportable operation and repeat-production approval; they are not tests that can be completed before the first prototype exists.

## Documents

The documents linked below are written in Korean.

| Document | Contents |
|---|---|
| [Full wiring](docs/wiring.md) | Components and footprints, every net, NC list, hierarchical pin directions |
| [Per-sheet review guide](docs/build/README.md) | The order in which to read and maintain the schematic |
| [Schematic review record](docs/schematic-review.md) | Discrepancies, ERC results, source identification, reproduction commands |
| [PCB outline](docs/01-pcb-outline.md) | 80×45mm outline, mounting sides and mechanics |
| [Stackup and rules](docs/02-pcb-stackup.md) | 4-layer stackup, net classes, widths and clearances |
| [Placement](docs/03-pcb-placement.md) | Signal-path, power and decoupling placement review |
| [PCB routing](docs/04-pcb-routing.md) | Main link, AUX, HPD, power and return-path review |
| [Pre-manufacturing checks](docs/05-pcb-drc-checklist.md) | PCB, mechanics, hardware testing and manufacturing outputs |

The authority for the current connections is the saved `.kicad_sch` files and the netlist extracted from them. PCB geometry and routing follow `.kicad_pcb`; project rules follow `.kicad_pro`.

## Licensing

- Hardware · [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt)
- Software and code examples · [AGPL-3.0-only](LICENSES/AGPL-3.0-only.txt)
- Documentation · [CC-BY-SA-4.0](LICENSES/CC-BY-SA-4.0.txt)

[License scope](LICENSE) · [Third-party notices and exclusions](THIRD_PARTY_NOTICES.md)
