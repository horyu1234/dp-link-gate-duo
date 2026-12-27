# Link Gate Duo

[English](README.md) · [Duo 설계 문서](docs/README.md) · [현재 1:1 보드](#동작-구조) · [실험 기록과 DP 시험 계획](docs/link-control.md)

**PC 두 대가 모니터 한 대를 공유합니다.** PC 1을 선택하면 PC 2에서는 모니터 케이블을 뽑았을 때처럼 활성 디스플레이 목록에서 해당 모니터가 사라지는 것이 목표입니다. OFF를 누르면 두 PC 모두에서 모니터를 분리합니다.

| 케이스 | 하판 각인 |
|:---:|:---:|
| ![케이스](docs/duo/enclosure.png) | ![하판 각인](docs/duo/enclosure-bottom.png) |
| **PCB 앞면** | **PCB 뒷면** |
| ![PCB 앞면](docs/duo/pcb-top.png) | ![PCB 뒷면](docs/duo/pcb-bottom.png) |

LGD-DP2 REV D06 · 케이스와 부품 실장 전 PCB의 설계 렌더링 / CAD renders of the enclosure and bare PCB

> [D12 변경 및 검증](docs/duo/revision-d12.md) · 모니터 쪽 AC 결합 커패시터와 U1 접지 홀을 추가하고 3313 적층으로 바꿨습니다. 패널과 제조 파일은 견적 요청용으로 준비했으며, 제조사 회신 전까지 생산 승인을 보류합니다. [발주 전 최종 검토](docs/duo/order-d12.md)
>
> **Link Gate Duo · LGD-DP2 · REV D12 · [KiCad 회로도](duo/link-gate-duo.kicad_sch)** — DP 2:1 MUX, 독립 HPD 게이트, ESP32-C3와 USB-C 전원·다운로드 회로를 포함합니다. [전체 배선](docs/duo/wiring.md), [후보 BOM](docs/duo/bom.csv), [풋프린트 검증](docs/duo/footprints.md)을 확인하세요. [4층 PCB](duo/link-gate-duo.kicad_pcb)의 배치·배선과 [정적 검사](docs/duo/pcb.md)를 마쳤습니다. 제작 검토와 실물 시험은 남아 있으며 펌웨어는 포함하지 않습니다. 루트 프로젝트와 발주 기록은 기존 1:1 보드용입니다.

66×80mm 보드 오른쪽에 [비절연 RS-485 나사 단자대](docs/duo/control-options.md)와 120Ω 종단 스위치를 배치했습니다. 버스 끝에서 별도 종단이 없을 때만 SW6을 켭니다. Modbus RTU 펌웨어는 미구현입니다. DP 입력 두 개는 후면, 모니터 출력은 왼쪽입니다. [케이스 STEP·STL과 조립 안내](mechanical/README.md), [케이스 기준 도면](docs/duo/enclosure.dxf)과 [4K 60Hz 필수 시험](docs/duo/validation.md)을 확인하세요. 실물 성능은 아직 검증하지 않았습니다.

DisplayPort는 VESA의 상표입니다. Link Gate Duo는 독립 프로젝트이며 VESA의 인증이나 후원을 받지 않았습니다.

## Duo의 목표 동작

```text
PC 1 ───── IN 1 ──┐
                  ├── 2:1 DP MUX ── OUT ── Monitor
PC 2 ───── IN 2 ──┘        │
                          MCU
                    [1] [2] [OFF]
```

| 버튼 | PC 1 | PC 2 |
|---|---|---|
| 1 | 모니터 연결 | 분리 |
| 2 | 분리 | 모니터 연결 |
| OFF | 분리 | 분리 |

여기서 **Hard Disconnect**는 비선택 입력의 메인 링크 4쌍과 AUX 두 선, HPD 경로를 모두 차단하는 것을 뜻합니다. 접지와 실드는 공유합니다. EDID를 에뮬레이션하지 않고 선택된 PC가 모니터 정보를 직접 읽도록 합니다.

전환할 때는 기존 입력을 먼저 끊고 두 입력이 모두 분리된 상태를 거쳐 새 입력을 연결합니다. 전원 차단·부팅·MCU 리셋 중에도 전체 분리가 목표입니다. 현재 1:1 보드는 무전원에서 릴레이로 우회 연결되므로 이 동작을 시험하려면 새 회로가 필요합니다.

## 설계 후보와 검증 순서

1. **분리 조건 확인.** [기존 HDMI 관찰과 DP 비교 시험](docs/link-control.md)을 바탕으로 1:1 보드에서 HPD 단독 개방과 AUX 동시 차단을 비교합니다. Windows와 macOS에서 실제 케이블 분리 시의 화면 목록·배치와 대조합니다.
2. **격리 검증.** 공통 HPD에는 AQY212GS PhotoMOS를 유지했습니다. MUX_EN LOW와 무전원 상태에서 누설·역급전·순간 재연결을 따로 확인합니다. 외부 기기 연결 전 U1의 무전원 허용 조건을 TI에 확인해야 합니다.
3. **두 입력의 링크 품질 확인.** USB-C 5V 전원, 4층 PCB와 JLCPCB 조립을 목표로 합니다. 두 경로 모두에서 DP 1.4 HBR3(8.1Gbps/lane × 4) 협상과 반복 전환 후 해상도·주사율·HDR·VRR 복구를 확인합니다.
4. **제어 기능 구현.** ESP32-C3에 연결한 선택·OFF 버튼 3개와 상태 LED 3개를 시험합니다. Wi-Fi 없이도 버튼으로 전환하고, 이후 MQTT·REST API와 Home Assistant 연동을 추가할 계획입니다.

---

## 현재 하드웨어 · DP Link Gate 1:1

> **v1.1-dev · 실물 미검증.** LCSC 재고 우선으로 회로·PCB를 수정했습니다. 목표는 DP 1.4 HBR3(8.1Gbps/lane)이며, 현재 발주 승인본은 아닙니다. [변경·검증·남은 조건](docs/revision-v1.1.md)을 확인하세요.

> **2026-09-20 후속 수정:** DP 두 포트를 Top으로 옮기고 교차 연결은 유지했습니다. CH340C 디커플링과 AUX 배선을 개선하고 AP63203 벅 전원을 적용했습니다. USB-C에는 **별도 정전압 5V DC, 1A 이상 전원**을 사용합니다. [수정·검증 기록](docs/revision-v1.1.md#f10-top-buck)을 확인하세요.

## 동작 구조

```text
GPU ── DP 케이블 ── J1 [DP Link Gate] J2 ── DP 케이블 ── 모니터
                            │
                         J3 USB-C
                       전원 + USB-UART
```

- **메인 링크:** 4개 차동쌍, 8개 신호선을 J1↔J2의 1↔12, 3↔10, 4↔9, 6↔7로 교차 연결합니다.
- **AUX:** U1 TS3USB221A를 ESP GPIO5로 제어합니다.
- **HPD:** U2 TS5A3160을 ESP GPIO4로 제어하며, 차단 시 GPU 측 HPD를 개방합니다. U2는 5V로 동작하고 NC 핀은 미연결입니다.
- **무전원 우회:** USB 전원이 없으면 K1/K2 릴레이의 NC 접점으로 AUX·HPD를 직결하는 설계입니다.
- **전원:** 별도 정전압 5V DC / 1A 이상 전원을 USB-C로 입력하고 AP63203으로 3.3V를 만듭니다. 양쪽 DP 20번 전원 핀은 각각 NC입니다.

아래는 전원과 릴레이 경로가 안정된 상태에서의 설계 의도입니다. 실제 모니터 인식과 전원 전환 동작은 별도 시험 대상입니다.

| 상태 | AUX | GPU 측 HPD |
|---|---|---|
| USB 전원 없음 | 릴레이 NC 경로로 우회 | 릴레이 NC 경로로 우회 |
| USB 전원 있음, 제어 GPIO 미구동 | 풀다운에 의해 연결 | GPIO4 제어 풀다운에 의해 개방 |
| 연결 제어 | GPIO5=LOW, 연결 | GPIO4=HIGH, 모니터 신호 전달 |
| 해제 제어 | GPIO5=HIGH, 차단 | GPIO4=LOW, 개방 |

**기존 1:1 보드 · 신호 및 전원 경로 · Legacy 1:1 board · Signal and power paths**

![기존 1:1 보드 · 신호 및 전원 경로 · Legacy 1:1 board · Signal and power paths](docs/block-diagram.svg)

## 주요 구성

| 구역 | 부품 / 역할 |
|---|---|
| DP 입출력 | J1=GPU 측, J2=모니터 측; 둘 다 Top, 보드 반대 가장자리 |
| AUX·HPD 스위치 | TS3USB221A, TS5A3160 |
| 우회 릴레이 | TQ2SA-5V × 2 |
| MCU | ESP-12F / ESP8266 |
| USB-UART | CH340C (3.3V) |
| 3.3V 전원 | AP63203WU-7 + 4.7µH |
| 조작·표시 | BOOT·RESET·USER 버튼, 전원·GPIO2·GPIO12 LED |

저장된 KiCad 외관은 검정 마스크·흰색 실크이며, **이번 시제품 발주 계획은 Green 마스크 / White 실크**입니다. 이번 수량에는 이전 Black 발주 지시 대신 새 사양을 적용합니다. 제품명과 조작 표시는 앞면, 제작자·케이스 문구는 뒷면에 배치했습니다. RESET 표시는 SW2의 기존 EN 제어를 뜻합니다. [외관·실크 배치](docs/03-pcb-placement.md#5-외관과-실크)를 참조하세요.

USB-UART·WiFi·USER 버튼을 통한 연결 제어는 펌웨어 구현 대상입니다. 부품 값, 지정 심볼과 풋프린트 전체는 [배선 문서](docs/wiring.md#components)에 있습니다.

## KiCad에서 열기

이 프로젝트는 KiCad 10 형식이며, 문서 대조에는 KiCad CLI 10.0.6을 사용했습니다.

1. [dp-link-gate-hw.kicad_pro](dp-link-gate-hw.kicad_pro)를 엽니다.
2. [루트 회로도](dp-link-gate-hw.kicad_sch)에서 Power, DP_Passthrough, AUX_HPD_Switch, MCU, Buttons 시트로 이동합니다.
3. [PCB](dp-link-gate-hw.kicad_pcb)를 열어 배치와 배선을 확인합니다.

KiCad 10 표준 라이브러리를 사용합니다. 공개본에는 회로도·PCB에 내장된 심볼과 풋프린트가 있으며 별도 로컬 라이브러리, 3D 모델, 제조 파일과 원가 절감 비교본은 제외했습니다. 라이브러리 갱신이나 풋프린트 치환 전에는 [부품·라이브러리 확인 가이드](docs/build/lcsc-import.md)를 읽고 핀·패드 번호를 대조합니다.

## 검증 상태

2026-09-20 후속 수정본은 54개 부품입니다. ERC 오류·경고 0, zone refill DRC 오류 0 / AUX 길이차 목표 경고 2 / 미연결 0 / 회로도 불일치 0입니다. 원본과 동일한 사본으로 GUI 열기·저장·닫기·재열기를 마쳤으며 자동 복구 알림과 넷리스트 변경이 없었습니다. 실물 시험은 미완료입니다. 세부 범위와 기존 무시 검사는 [정밀 검토 기록](docs/schematic-review.md#precision-review-20260920)을 따릅니다.

[최종 검사와 변경 기록](docs/revision-v1.1.md), [LCSC 선정표](docs/parts/lcsc-selection.csv)를 확인하세요. 재고는 조회값이며 확보된 재고가 아닙니다. JLCPCB 릴레이 조달, 전원·열 조건, HBR3 채널, 실물 시험은 별도 확인이 필요합니다. 펌웨어는 포함하지 않습니다. [전류·열 예산](docs/power-budget.md), [DP 핀 매핑](docs/dp-port-mapping.md), [실물 합격 기준](docs/bench-validation.md)을 별도로 정리했습니다.

## JLCPCB 시제품 발주 계획 — 2026-09-20

사용자가 제시한 전체 발주 옵션과 제조사 전달용 임피던스 표는 [README.md의 발주 사양](README.md#planned-jlcpcb-prototype-order--2026-09-20)에 기록했습니다. 10장, 80×45mm, 4층 FR-4 TG135, 1.6mm, **JLC04161H-7628**, 외층 1oz/내층 0.5oz, **임피던스 제어 ±10%**, Green/White, Plugged via, 유연 HASL, Flying Probe, 생산 파일 확인 Yes입니다. 주문 완료·제조사 승인 기록은 아닙니다.

**제조사 CAM·실장 확인 후 검증용 시제품 10장 제작은 진행할 수 있습니다.** 임피던스 목표는 DP 메인 링크/AUX **차동 100Ω**, USB **차동 90Ω**이며 L1=F.Cu, L2=In1.Cu GND, L3=In2.Cu GND, L4=B.Cu 순서를 명시해야 합니다. 실제 TG135 재질 기준 계산·허용오차를 확인하고, 미세 피치 U1/D1의 실장에는 HASL보다 ENIG를 권장합니다. J1/J2의 PCB 두께 1.60±0.05mm와 실드 슬롯·납땜 공정, PCBA 부품/회전도 확인 대상입니다.



## 문서 안내

| 문서 | 내용 |
|---|---|
| [전체 배선](docs/wiring.md) | 부품·풋프린트, 모든 넷, NC, 계층 핀 방향 |
| [시트별 확인 가이드](docs/build/README.md) | 회로도를 읽고 유지보수하는 순서 |
| [회로도 검토 기록](docs/schematic-review.md) | 불일치, ERC 결과, 원본 식별, 재현 명령 |
| [PCB 외곽](docs/01-pcb-outline.md) | 80×45mm 외곽, 실장 면과 기구 |
| [스택업과 규칙](docs/02-pcb-stackup.md) | 4층 스택업, net class, 폭·간격 |
| [부품 배치](docs/03-pcb-placement.md) | 신호 경로와 전원·디커플링 배치 점검 |
| [PCB 배선](docs/04-pcb-routing.md) | 메인 링크·AUX·HPD·전원·리턴 점검 |
| [제작 전 확인](docs/05-pcb-drc-checklist.md) | PCB·기구·실물 시험과 제조 산출물 |

현재 연결의 기준은 저장된 `.kicad_sch`와 그 파일에서 추출한 넷리스트입니다. PCB 형상·배선은 `.kicad_pcb`, 프로젝트 규칙은 `.kicad_pro`를 기준으로 합니다.

## 라이선스

- 하드웨어 · [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt)
- 소프트웨어 및 예제 코드 · [AGPL-3.0-only](LICENSES/AGPL-3.0-only.txt)
- 문서 · [CC-BY-SA-4.0](LICENSES/CC-BY-SA-4.0.txt)

[적용 범위](LICENSE) · [외부 자료와 제외 항목](THIRD_PARTY_NOTICES.md)
