# 01 · Power 시트 확인

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

v1.1-dev 기준. 원본은 `sheets/power.kicad_sch`, 전체 넷은 [wiring](../wiring.md)이다.

J3=HRO TYPE-C-31-M-12(C165948). A/B의 VBUS는 F1 1A PTC(BSMD1206-100-6V, C883129)를 거쳐 +5V_USB, CC1/CC2는 각각 5.1kΩ로 GND, D±는 같은 신호끼리 합친다. SBU는 NC다. D3 SMF5.0A의 K=+5V_USB, A=GND이고 C1 10uF도 레일에 병렬이다. U5 AP63203WU-7(C780769)은 FB1=+3V3, EN2/VIN3=+5V_USB, GND4, SW5=BUCK_SW, BST6=BUCK_BST다. SW→L1 4.7µH→+3V3이며 C12 100nF는 BST–SW다. C2 22µF와 C13 100nF가 입력, C3/C6 각 22µF가 출력 바이패스다. C2/C3/C6는 25V X5R 1206(C12891), L1은 TDK VLS5045EX-4R7M(C307876) 전용 랜드다. 핀 기능과 실제 번호는 [선정·열 계산](../power-budget.md)을 따른다.

## CH340C 3.3V 동작

| 핀 | 연결 |
|---|---|
| 16 VCC / 4 V3 | 모두 +3V3, C9/C10 각 100nF 바이패스 |
| 1 GND / 15 R232 | GND |
| 2 TXD | UART_RX_ESP → R13 → ESP RXD21 |
| 3 RXD | UART_TX_ESP ← R14 ← ESP TXD22 |
| 5 UD+ / 6 UD− | USB_D+ / USB_D− |
| 13 DTR# / 14 RTS# | MCU 교차 결합 NPN 회로 |
| 7~12 | NC |

기존 CH340X의 5V VCC, V3 단독 바이패스, R17 TNOW 모드 저항 설명은 적용하지 않는다. 후속 HPD 개방 설계에서는 R17을 제거했다. +3V3의 UART 레벨을 사용하므로 직렬저항을 레벨 변환기로 가정하지 않는다.

전원은 외부 안정화 5V DC / 1A 이상이다. U2/C5는 +5V_USB로 구동하고 나머지 로직은 +3V3를 쓴다. 일반 PC USB 포트의 suspend 전류 조건은 상시 동작 요구 사항에서 제외한다. 벅 효율·열 계산, F1 온도 디레이팅과 WiFi 피크 시험은 [전원 예산](../power-budget.md)과 [실물 시험](../bench-validation.md)을 따른다. C9→VCC16은 2.125mm, C10→V3(4)는 2.025mm로 짧게 재배선하고 각 GND 로컬 비아를 확보했다.
