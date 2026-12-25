# 현재 회로도의 핀 연결 기록

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 전용 배선표](duo/wiring.md)

> v1.1-dev · 2026-09-20 · KiCad CLI 10.0.6의 루트 kicadxml 넷리스트 기준. 전원 심볼 제외 54개 부품, 연결 넷 49개, NC 넷 32개.

핀 번호는 수정한 회로도와 PCB 패드 번호다. 실제 부품의 패키지 검토와 남은 실물 시험은 [v1.1 변경 기록](revision-v1.1.md#f10-top-buck)에 기록한다. `Ref.핀번호`가 같은 행에 있으면 직접 같은 넷이며, 스위치 내부의 상태별 도통은 별도다.

<a id="components"></a>

## 1. 부품 값과 지정 풋프린트

### /AUX_HPD_Switch/

| Ref | Value | 심볼 | Footprint | LCSC |
|---|---|---|---|---|
| `C4` | `100nF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C14663` |
| `C5` | `100nF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C14663` |
| `D1` | `TPD2E2U06DRLR` | `DPLinkGate:TPD2E2U06DRLR` | `Package_TO_SOT_SMD:SOT-553` | `C1972959` |
| `D2` | `PESD5V0S1BA` | `Device:D_TVS` | `Diode_SMD:D_SOD-323` | `C19224` |
| `D4` | `1N4148WS` | `Device:D` | `Diode_SMD:D_SOD-323` | `C2128` |
| `D5` | `1N4148WS` | `Device:D` | `Diode_SMD:D_SOD-323` | `C2128` |
| `K1` | `TQ2SA-5V_C2858038` | `DPLinkGate:TQ2SA-5V_C2858038` | `DPLinkGate:TQ2SA_Panasonic` | `C2858038` |
| `K2` | `TQ2SA-5V_C2858038` | `DPLinkGate:TQ2SA-5V_C2858038` | `DPLinkGate:TQ2SA_Panasonic` | `C2858038` |
| `R4` | `10k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C25804` |
| `R5` | `10k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C25804` |
| `U1` | `TS3USB221ARSER` | `DPLinkGate:TS3USB221ARSER` | `Package_DFN_QFN:Texas_UQFN-10_1.5x2mm_P0.5mm` | `C128396` |
| `U2` | `TS5A3160DBVR` | `DPLinkGate:TS5A3160DBVR` | `Package_TO_SOT_SMD:SOT-23-6` | `C185770` |

### /Buttons/

| Ref | Value | 심볼 | Footprint | LCSC |
|---|---|---|---|---|
| `SW1` | `BOOT` | `Switch:SW_Push` | `Button_Switch_SMD:SW_SPST_TL3342` | `C2886898` |
| `SW2` | `EN` | `Switch:SW_Push` | `Button_Switch_SMD:SW_SPST_TL3342` | `C2886898` |
| `SW3` | `USER` | `Switch:SW_Push` | `Button_Switch_SMD:SW_SPST_TL3342` | `C2886898` |

### /DP_Passthrough/

| Ref | Value | 심볼 | Footprint | LCSC |
|---|---|---|---|---|
| `J1` | `3VD51203-3D6A-7H` | `DPLinkGate:3VD51203-3D6A-7H` | `DPLinkGate:DP-SMD_3VD51203-3D6A-7H` | `C2761456` |
| `J2` | `3VD51203-3D6A-7H` | `DPLinkGate:3VD51203-3D6A-7H` | `DPLinkGate:DP-SMD_3VD51203-3D6A-7H` | `C2761456` |

### /MCU/

| Ref | Value | 심볼 | Footprint | LCSC |
|---|---|---|---|---|
| `C7` | `100nF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C14663` |
| `C8` | `10uF` | `Device:C` | `Capacitor_SMD:C_0805_2012Metric` | `C15850` |
| `C11` | `1uF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C1592` |
| `LED2` | `blue` | `Device:LED` | `LED_SMD:LED_0805_2012Metric` | `C2293` |
| `LED3` | `yellow` | `Device:LED` | `LED_SMD:LED_0805_2012Metric` | `C2296` |
| `Q1` | `MMBT2222A` | `Transistor_BJT:Q_NPN_BEC` | `Package_TO_SOT_SMD:SOT-23` | `C8512` |
| `Q2` | `MMBT2222A` | `Transistor_BJT:Q_NPN_BEC` | `Package_TO_SOT_SMD:SOT-23` | `C8512` |
| `R6` | `10k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C25804` |
| `R7` | `10k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C25804` |
| `R8` | `10k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C25804` |
| `R9` | `10k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C25804` |
| `R10` | `10k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C25804` |
| `R12` | `470` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C23179` |
| `R13` | `1k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C21190` |
| `R14` | `1k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C21190` |
| `R15` | `1k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C21190` |
| `R16` | `1k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C21190` |
| `R18` | `470` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C23179` |
| `U3` | `ESP-12F` | `RF_Module:ESP-12F` | `DPLinkGate:ESP-12F_KiCadPins` | `C82891` |

### /Power/

| Ref | Value | 심볼 | Footprint | LCSC |
|---|---|---|---|---|
| `C1` | `10uF` | `Device:C` | `Capacitor_SMD:C_0805_2012Metric` | `C15850` |
| `C2` | `22uF` | `Device:C` | `Capacitor_SMD:C_1206_3216Metric` | `C12891` |
| `C3` | `22uF` | `Device:C` | `Capacitor_SMD:C_1206_3216Metric` | `C12891` |
| `C6` | `22uF` | `Device:C` | `Capacitor_SMD:C_1206_3216Metric` | `C12891` |
| `C9` | `100nF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C14663` |
| `C10` | `100nF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C14663` |
| `C12` | `100nF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C14663` |
| `C13` | `100nF` | `Device:C` | `Capacitor_SMD:C_0603_1608Metric` | `C14663` |
| `D3` | `SMF5.0A` | `Device:D_Zener` | `Diode_SMD:D_SOD-123F` | `C151296` |
| `F1` | `1A PTC` | `Device:Polyfuse` | `Fuse:Fuse_1206_3216Metric` | `C883129` |
| `J3` | `TYPE-C-31-M-12` | `Connector:USB_C_Receptacle_USB2.0_16P` | `Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12` | `C165948` |
| `L1` | `4.7uH` | `Device:L` | `DPLinkGate:L_TDK_VLS5045EX` | `C307876` |
| `LED1` | `yellow-green` | `Device:LED` | `LED_SMD:LED_0805_2012Metric` | `C98221` |
| `R1` | `5.1k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C23186` |
| `R2` | `5.1k` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C23186` |
| `R11` | `470` | `Device:R` | `Resistor_SMD:R_0603_1608Metric` | `C23179` |
| `U4` | `CH340C` | `DPLinkGate:CH340C` | `Package_SO:SOIC-16_3.9x9.9mm_P1.27mm` | `C84681` |
| `U5` | `AP63203WU` | `Regulator_Switching:AP63203WU` | `Package_TO_SOT_SMD:TSOT-23-6` | `C780769` |

<a id="nets"></a>

## 2. 전체 연결망

| 넷 | 연결 단자 |
|---|---|
| `+3V3` | `C3.1`, `C4.1`, `C6.1`, `C7.1`, `C8.1`, `C9.1`, `C10.1`, `L1.2`, `R6.1`, `R7.1`, `R8.2`, `R10.2`, `R12.2`, `U1.10`, `U3.8`, `U4.4`, `U4.16`, `U5.1` |
| `+5V_USB` | `C1.1`, `C2.1`, `C5.1`, `C13.1`, `D3.1`, `D4.1`, `D5.1`, `F1.2`, `K1.1`, `K2.1`, `R11.1`, `U2.5`, `U5.2`, `U5.3` |
| `/AUX_EN` | `R4.1`, `U1.6`, `U3.20` |
| `/AUX_GPU_N` | `J1.17`, `K1.9`, `U1.2` |
| `/AUX_GPU_P` | `J1.15`, `K1.2`, `U1.1` |
| `/AUX_HPD_Switch/AUX_SW_OUT_N` | `K1.7`, `U1.7` |
| `/AUX_HPD_Switch/AUX_SW_OUT_P` | `K1.4`, `U1.8` |
| `/AUX_HPD_Switch/HPD_SW_OUT` | `K2.4`, `U2.1` |
| `/AUX_MON_N` | `D1.5`, `J2.17`, `K1.8` |
| `/AUX_MON_P` | `D1.3`, `J2.15`, `K1.3` |
| `/CH340_DTR` | `Q1.2`, `R16.1`, `U4.13` |
| `/CH340_RTS` | `Q2.2`, `R15.1`, `U4.14` |
| `/DP_Passthrough/ML0_N` | `J1.3`, `J2.10` |
| `/DP_Passthrough/ML0_P` | `J1.1`, `J2.12` |
| `/DP_Passthrough/ML1_N` | `J1.6`, `J2.7` |
| `/DP_Passthrough/ML1_P` | `J1.4`, `J2.9` |
| `/DP_Passthrough/ML2_N` | `J1.9`, `J2.4` |
| `/DP_Passthrough/ML2_P` | `J1.7`, `J2.6` |
| `/DP_Passthrough/ML3_N` | `J1.12`, `J2.1` |
| `/DP_Passthrough/ML3_P` | `J1.10`, `J2.3` |
| `/ESP_EN` | `C11.1`, `Q2.3`, `R6.2`, `SW2.1`, `U3.3` |
| `/ESP_GPIO0` | `Q1.3`, `R7.2`, `SW1.1`, `U3.18` |
| `/HPD_EN` | `R5.1`, `U2.6`, `U3.19` |
| `/HPD_GPU` | `J1.18`, `K2.2`, `U2.4` |
| `/HPD_MON` | `D2.2`, `J2.18`, `K2.3` |
| `/Power/BUCK_BST` | `C12.1`, `U5.6` |
| `/Power/BUCK_SW` | `C12.2`, `L1.1`, `U5.5` |
| `/Power/USB_CC1` | `J3.A5`, `R1.2` |
| `/Power/USB_CC2` | `J3.B5`, `R2.2` |
| `/Power/USB_D+` | `J3.A6`, `J3.B6`, `U4.5` |
| `/Power/USB_D-` | `J3.A7`, `J3.B7`, `U4.6` |
| `/UART_RX_ESP` | `R13.2`, `U4.2` |
| `/UART_TX_ESP` | `R14.2`, `U4.3` |
| `/USER_BTN` | `R10.1`, `SW3.1`, `U3.7` |
| `GND` | `C1.2`, `C2.2`, `C3.2`, `C4.2`, `C5.2`, `C6.2`, `C7.2`, `C8.2`, `C9.2`, `C10.2`, `C11.2`, `C13.2`, `D1.4`, `D2.1`, `D3.2`, `D4.2`, `D5.2`, `J1.2`, `J1.5`, `J1.8`, `J1.11`, `J1.16`, `J1.21`, `J1.22`, `J1.23`, `J1.24`, `J2.2`, `J2.5`, `J2.8`, `J2.11`, `J2.16`, `J2.21`, `J2.22`, `J2.23`, `J2.24`, `J3.A1`, `J3.A12`, `J3.B1`, `J3.B12`, `J3.SH`, `K1.10`, `K2.10`, `LED1.1`, `LED3.1`, `R1.1`, `R2.1`, `R4.2`, `R5.2`, `R9.2`, `SW1.2`, `SW2.2`, `SW3.2`, `U1.5`, `U1.9`, `U2.2`, `U3.15`, `U4.1`, `U4.15`, `U5.4` |
| `Net-(F1-Pad1)` | `F1.1`, `J3.A4`, `J3.A9`, `J3.B4`, `J3.B9` |
| `Net-(J1-CONFIG1)` | `J1.13`, `J2.13` |
| `Net-(J1-CONFIG2)` | `J1.14`, `J2.14` |
| `Net-(J1-RETURN)` | `J1.19`, `J2.19` |
| `Net-(LED1-A)` | `LED1.2`, `R11.2` |
| `Net-(LED2-A)` | `LED2.2`, `R12.1` |
| `Net-(LED2-K)` | `LED2.1`, `R8.1`, `U3.17` |
| `Net-(LED3-A)` | `LED3.2`, `R18.2` |
| `Net-(Q1-B)` | `Q1.1`, `R15.2` |
| `Net-(Q2-B)` | `Q2.1`, `R16.2` |
| `Net-(U3-GPIO1/TXD)` | `R14.1`, `U3.22` |
| `Net-(U3-GPIO12)` | `R18.1`, `U3.6` |
| `Net-(U3-GPIO15)` | `R9.1`, `U3.16` |
| `Net-(U3-GPIO3/RXD)` | `R13.1`, `U3.21` |

<a id="nc"></a>

## 3. NC 단자

| 단자 | 핀 이름 |
|---|---|
| `D1.1` | `NC_1` |
| `D1.2` | `NC_2` |
| `J1.20` | `DP_PWR_20` |
| `J2.20` | `DP_PWR_20` |
| `J3.A8` | `SBU1_A8` |
| `J3.B8` | `SBU2_B8` |
| `K1.5` | `5_5` |
| `K1.6` | `6_6` |
| `K2.5` | `5_5` |
| `K2.6` | `6_6` |
| `K2.7` | `7_7` |
| `K2.8` | `8_8` |
| `K2.9` | `9_9` |
| `U1.3` | `2D+_3` |
| `U1.4` | `2D-_4` |
| `U2.3` | `NC_3` |
| `U3.2` | `ADC_2` |
| `U3.9` | `CS0_9` |
| `U3.11` | `GPIO9_11` |
| `U3.12` | `GPIO10_12` |
| `U3.5` | `GPIO14_5` |
| `U3.4` | `GPIO16_4` |
| `U3.10` | `MISO_10` |
| `U3.13` | `MOSI_13` |
| `U3.14` | `SCLK_14` |
| `U3.1` | `~{RST}_1` |
| `U4.7` | `NC_7` |
| `U4.8` | `NC_8` |
| `U4.9` | `~{CTS}_9` |
| `U4.12` | `~{DCD}_12` |
| `U4.10` | `~{DSR}_10` |
| `U4.11` | `~{RI}_11` |

<a id="hierarchy"></a>

## 4. 계층 핀 방향

AUX는 양방향, HPD는 모니터에서 GPU 방향이다. Power의 UART_RX_ESP는 출력, UART_TX_ESP는 입력이다. Buttons는 수동 접점이다.

| 시트 | 핀 | 루트 | 하위 시트 |
|---|---|---|---|
| Power | `CH340_DTR` | output | output |
| Power | `CH340_RTS` | output | output |
| Power | `UART_RX_ESP` | output | output |
| Power | `UART_TX_ESP` | input | input |
| DP_Passthrough | `AUX_GPU_N` | bidirectional | bidirectional |
| DP_Passthrough | `AUX_GPU_P` | bidirectional | bidirectional |
| DP_Passthrough | `AUX_MON_N` | bidirectional | bidirectional |
| DP_Passthrough | `AUX_MON_P` | bidirectional | bidirectional |
| DP_Passthrough | `HPD_GPU` | input | input |
| DP_Passthrough | `HPD_MON` | output | output |
| AUX_HPD_Switch | `AUX_EN` | input | input |
| AUX_HPD_Switch | `AUX_GPU_N` | bidirectional | bidirectional |
| AUX_HPD_Switch | `AUX_GPU_P` | bidirectional | bidirectional |
| AUX_HPD_Switch | `AUX_MON_N` | bidirectional | bidirectional |
| AUX_HPD_Switch | `AUX_MON_P` | bidirectional | bidirectional |
| AUX_HPD_Switch | `HPD_EN` | input | input |
| AUX_HPD_Switch | `HPD_GPU` | output | output |
| AUX_HPD_Switch | `HPD_MON` | input | input |
| MCU | `AUX_EN` | output | output |
| MCU | `CH340_DTR` | input | input |
| MCU | `CH340_RTS` | input | input |
| MCU | `ESP_EN` | passive | passive |
| MCU | `ESP_GPIO0` | passive | passive |
| MCU | `HPD_EN` | output | output |
| MCU | `UART_RX_ESP` | input | input |
| MCU | `UART_TX_ESP` | output | output |
| MCU | `USER_BTN` | input | input |
| Buttons | `ESP_EN` | passive | passive |
| Buttons | `ESP_GPIO0` | passive | passive |
| Buttons | `USER_BTN` | passive | passive |

## 5. 재추출

루트 회로도에서 [재현 명령](schematic-review.md#reproduce)으로 추출한다. 구매용 제조사 번호와 재고 확인 출처는 [선정부품 CSV](parts/lcsc-selection.csv)를 따른다.

2026-09-20 독립 원가 절감 비교본(공개본 제외)은 SW1~3를 XKB TS-1187A-B-A-B 전용 랜드로, C11을 CL10A105KB8NNNC로 변경했다. 연결은 원본과 동일하며 위 본문은 루트 원본 기준이다.
