# 03 · AUX/HPD Switch 시트 확인

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

v1.1-dev 기준. 원본은 `sheets/aux_hpd_switch.kicad_sch`다.

| 부품 | 핀 연결 |
|---|---|
| U1 TS3USB221ARSER | 1/2=GPU AUX±, 8/7=스위치 출력±, 3/4=NC, 5=GND, 6=AUX_EN(GPIO5), 9=GND, 10=+3V3 |
| U2 TS5A3160DBVR | 1 NO=HPD_SW_OUT, 2=GND, 3 NC=미연결, 4 COM=HPD_GPU, 5=+5V_USB, 6=HPD_EN(GPIO4) |
| D1 TPD2E2U06DRLR | 3=AUX_MON_P, 5=AUX_MON_N, 4=GND, 1/2=NC |
| D2 PESD5V0S1BA,115 | HPD_MON↔GND、양방향 |

U1은 RSE UQFN-10 1.5×2mm, 피치 0.5mm다. S=LOW 고정으로 OE# LOW에서 AUX 연결, HIGH에서 차단된다. U2는 IN LOW에서 미연결 NC를 선택해 HPD를 개방하고, HIGH에서 NO를 연결한다. R4/R5 10k는 제어 입력의 기본 AUX 연결·HPD 개방을 정한다. HPD 신호의 R3/R17은 제거했다. TS5A3160은 make-before-break지만 NC에 GND 부하가 없으므로 전환 중 HPD-GND shunt도 없다. [TI 데이터시트와 동작 해석](../revision-v1.1.md)을 따른다.

## 우회 릴레이

| 핀 | K1 | K2 |
|---|---|---|
| 1/10 | +5V_USB/GND 코일 | +5V_USB/GND 코일 |
| 2 NC1 | AUX_GPU_P | HPD_GPU |
| 3 COM1 | AUX_MON_P | HPD_MON |
| 4 NO1 | AUX_SW_OUT_P | HPD_SW_OUT |
| 7 NO2 / 8 COM2 / 9 NC2 | AUX_SW_OUT_N / AUX_MON_N / AUX_GPU_N | 모두 NC |
| 5/6 | NC | NC |

코일 무전원에서 NC 우회, 여자 시 NO IC 경로다. D4/D5는 1N4148WS, K=5V/A=GND다. 우회 중에도 U1/U2의 GPU 쪽 IO가 연결망에 남는다. AUX 공통모드, 전원 과도, 접점 바운스, HPD 개방 시 입력 상태와 시스템 ESD는 실물 시험 대상이다. 두 릴레이가 항상 동시에 전환한다고 가정하지 않는다.

2026-09-20 후속 PCB의 GPU/출력/모니터 실제 경로, 비아·분기·GND 리턴과 남은 0.127mm 목표 경고는 [배선 문서](../04-pcb-routing.md)를 따른다. 전체 넷의 구리 길이 합을 실제 경로 스큐로 해석하지 않는다.
