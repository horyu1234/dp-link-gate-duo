# Link Gate Duo · LGD-DP2 · REV D12 · 2:1 스위치와 전원·제어부

2026-12-26 · [KiCad 프로젝트](../../duo/link-gate-duo.kicad_pro) · [단일 루트 회로도](../../duo/link-gate-duo.kicad_sch) · [전용 심볼](../../duo/Duo.kicad_sym) · [시험 계획](validation.md)

**연결 검토용 초안이다.** J1과 J2는 각각 PC 1과 PC 2 입력, J3는 모니터 출력이다. **D01과 달리 J4와 TP1~TP9는 뒷면 관측 전용이다. J4에 전원이나 외부 GPIO를 연결하지 않는다.** J5가 USB-C 전원과 데이터 입력이다. 기존 1:1 보드와 부품 번호를 공유하지 않는다. 136개 위치의 [후보 BOM](bom.csv)과 [랜드 검토 기록](footprints.md)이 있다. J4와 TP1~TP9는 DNP다. [패드별 넷과 측정 위치](pcb.md#뒷면-디버깅-패드)를 참고한다.

## DP 포트와 U1 TMUXHS4612IRETT

각 열은 기재 순서대로 대응한다. ±는 보드 넷의 P/N 기준이다. 메인 링크는 A·B·C 모두 보드 P를 IC −에, N을 IC +에 연결해 수동 경로 양단에서 극성을 함께 뒤집었다. 두 케이블의 [교차 매핑](../dp-port-mapping.md)을 고려해 출력 커넥터의 메인 링크 번호를 반대로 배선했다. 세 포트의 AUX 극성과 HPD 번호는 그대로 유지한다.

| 신호 | J1 또는 J2 핀 | A (J1) | B (J2) | 공통 (J3) | J3 핀 |
|---|---|---|---|---|---|
| U1 ML0 ± | 1 / 3 | 35 / 34 | 27 / 26 | 4 / 5 | 12 / 10 |
| U1 ML1 ± | 4 / 6 | 33 / 32 | 25 / 24 | 6 / 7 | 9 / 7 |
| U1 ML2 ± | 7 / 9 | 31 / 30 | 23 / 22 | 8 / 9 | 6 / 4 |
| U1 ML3 ± | 10 / 12 | 29 / 28 | 21 / 20 | 10 / 11 | 3 / 1 |
| U1 AUX ± | 15 / 17 | 17 / 39 | 19 / 38 | 16 / 40 | 15 / 17 |
| U1 HPD | 18 | 12 | 13 | 14 | U2.3 → U2.4 → 18 |

- 각 커넥터 2/5/8/11/16과 실드 21~24는 공통 GND다. DP_PWR 20은 각각 NC다.
- J1의 13/14는 A_CFG1/2 → R22/23, J2는 B_CFG1/2 → R24/25, J3는 C_CFG1/2 → R26/27이다. 각 핀은 별도 1MΩ을 통해 GND로 연결한다. 세 포트 19 RETURN은 공통 GND다. [설계 근거](revision-d06.md)를 참조한다.
- U1.36은 V3V3, 15/18/37과 EP 41은 GND다. [TI 핀표](https://www.ti.com/lit/ds/symlink/tmuxhs4612.pdf#page=3)를 따른다.
- J3와 U1 사이의 메인 링크에는 C18~25 각 220nF가 직렬로 있다. C18/19, C20/21, C22/23, C24/25가 ML0~3의 P/N 순서이며 1번은 MON_ML(J3와 D25~32), 2번은 C_ML(U1과 R32~39)이다.
- R32/33, R34/35, R36/37, R38/39는 각각 C_ML0~3의 P/N 순서다. 각 1번은 신호, 2번은 VBIAS이며 10kΩ이다.
- V3V3 → D40.2(A) → D40.1(K) → VISO → R40.2 → R40.1 → VBIAS. R31과 C17은 각 1번이 VBIAS, 2번이 GND다. R31/R40은 각각 1kΩ이며 C17은 100nF다.

## 분리 시퀀스와 J4

J4.1=V3V3, 2=GND, 3=SEL_B, 4=MUX_EN이다. 고임피던스 계측기만 사용한다. U1 전원망에는 C1/C2 각 100nF를 둔다.

| 기능 | U3 모듈 핀 | 제어 대상 | 기본값 |
|---|---|---|---|
| MUX_EN | 18 / GPIO0 | U1.1 EN | R2 1kΩ 풀다운, LOW에서 차단 |
| SEL_B | 17 / GPIO1 | R28 1kΩ → SEL_RC → U1.2 및 U1.3 | R1 10kΩ 및 C15 1nF로 GND, LOW는 A, HIGH는 B |
| HPD_EN | 15 / GPIO3 | R20 180Ω → U2.1 | R13 10kΩ LOW, HPD 개방 |

[Panasonic AQY212GS](https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy212gs) U2의 1/2는 HPD_LED/GND, 3/4는 C_HPD/MON_HPD다. 기존 C6은 제거했다. R13은 GPIO3 제어선에만 걸린다. HPD 신호에는 풀업·풀다운을 두지 않는다. 전환 전 HPD_EN을 내리고 접점이 열린 뒤 MUX_EN을 내린다. [전환 조건](behavior.md)을 따른다.

## MCU와 조작부

SW1~5는 XKB TS-1187A-B-A-B, 작동력 160gf다. [랜드와 조작 조건](revision-d11.md)을 참조한다.

[ESP32-C3-WROOM-02 핀 및 부팅 조건](https://documentation.espressif.com/esp32-c3-wroom-02_datasheet_en.pdf)에 따라 U3.1은 V3V3, 9/19는 GND, C3/C4는 10µF/100nF다. EN(2)은 R3 10kΩ 풀업과 C5 1µF로 지연한다.

| 입력·표시 | U3 핀 및 GPIO | 회로 |
|---|---|---|
| SW1 / SW2 / SW3 | 6·10·12 / GPIO7·10·21 | PC 1·PC 2·OFF, R7~9 10kΩ 풀업, 누르면 LOW |
| LED1 / LED2 / LED3 | 3·4·5 / GPIO4·5·6 | PC 1·PC 2·OFF, R10~12 1kΩ 직렬, HIGH 점등 |
| 부트 스트랩 | 16·7·8 / GPIO2·8·9 | R4~6 10kΩ 풀업, SW4는 GPIO9, SW5는 EN을 접지 |
| USB D− / D+ | 13·14 / GPIO18·19 | R16/R17 각 22Ω 직렬, J5 A7/B7 및 A6/B6 |

SW4를 누른 상태에서 SW5를 눌렀다 놓고 부트 모드 진입 후 SW4를 놓는 다운로드 절차를 시험한다. SW3는 R21 1kΩ을 통해 GPIO21에 연결된다. 부팅 TX가 끝난 뒤 GPIO21을 입력으로 설정하고 UART0 로그 출력을 해제한다. UART는 GPIO 매트릭스로 별도 배정한다. 부팅 중 출력 전이와 버튼 오검출을 측정한다.

## RS-485 자동 방향 제어

[THVD1406DR](https://www.ti.com/lit/ds/symlink/thvd1406.pdf) SOIC-8, [LCSC C5215918](https://www.lcsc.com/product-image/C5215918.html). [Modbus RTU 배선과 레지스터](control-options.md)를 따른다.

| U5 핀 | 연결 |
|---|---|
| 1 R | MB_RO → R18 1kΩ → MB_RX → U3.11 GPIO20 (기본 RX). |
| 2 RE# | GND, 수신 상시 활성 |
| 3 SHDN# | U3.2 EN, 외부 리셋 LOW에서 정지 |
| 4 D | U3.7 GPIO8 STRAP8, R5 10kΩ 풀업 유지. 부팅 후 UART TX로 전환하며 유휴 HIGH 유지 |
| 5 GND | GND, J6.3 공통 |
| 6 A / 7 B | J6.2 D1(+) / J6.1 D0(−) |
| 8 VCC | V3V3, C12 100nF로 GND 바이패스 |

### J6 단자대와 SW6 종단

J6은 뒤에서 앞 순서로 1 B−, 2 A+, 3 GND다. RS_B → SW6.2(COM) → SW6.3 → RS_TERM → R19.1 → R19.2 → RS_A가 종단 경로다. SW6.1은 NC, SH 네 곳은 GND다. 2–3 접점에서 120Ω이 연결되고 2–1 접점에서 열린다. 전환에는 MCU가 필요 없다.

## 전원과 보호

- J5 TYPE-C-31-M-12의 A5/B5에 R14/R15 각각 5.1kΩ Rd, SBU는 NC다. A4/A9/B4/B9 → F1 1A PTC → V5. D1 SMF5.0A의 K는 V5, A는 GND다.
- [U6 TPS22810DBVR](https://www.ti.com/lit/ds/symlink/tps22810.pdf) 1 VIN·3 EN/UVLO=V5, 2 GND, 4 CT=SLEW, 5 QOD=NC, 6 VOUT=V5_SW. C13 1µF는 V5–GND, C14 27nF는 GND–CT다. TP1은 스위치 앞이며 출력은 C7에서 측정한다.
- [U4 AP63200WU-7](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf)은 2 EN·3 IN=V5_SW, 4=GND, 5 SW → L1 6.8µH → V3V3, 1 FB=BUCK_FB다. R29 196kΩ과 C16 100pF는 V3V3–FB 병렬, R30 62kΩ은 FB–GND다. C9 100nF는 6 BST와 SW 사이, C7/C8 22µF/100nF는 입력, C10/C11 각 22µF는 출력이다.
- [TPD2E2U06DRLR](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf) D2~4는 각각 A/B/C AUX, D5는 USB에 배정한다. 3=+, 5=−, 4=GND, 1/2=NC다. D6~8은 각 DP 포트 HPD와 GND 사이의 양방향 PESD5V0S1BA다. D9~16 / D17~24 / D25~32는 각각 A/B/MON의 ML0 P,N부터 ML3 P,N까지 순서대로 연결한다. D33~39는 CC1, CC2, KEY1, KEY2, KEY_OFF, BOOT, EN 순이다. 모두 1번 신호, 2번 GND다.
- 별도 안정화 5V 전원으로 시작한다. PC 직접 연결 전 VBUS 돌입전류, 열거 전 소비전류, suspend와 Wi-Fi 피크 부하를 검토한다. U6의 상승시간과 실제 돌입전류를 측정한다. 다운로드 시험에는 전원 충돌을 방지한 데이터·전원 분리 지그를 사용한다.

## 확인 결과와 보류 사항

2026-12-26 KiCad CLI 10.0.9에서 단일 루트의 XML 넷리스트와 BOM을 대조했다. 부품 136개, 핀 433개, 넷 104개다. J3.18은 MON_HPD이며 U1.14는 U2.3에 연결된다. GUI 저장·재열기는 [미확인](revision-d12.md)이다.

ERC 오류 0, 경고 0, 제외 0. 기본 무시 항목은 단독 전역 라벨, 4방향 접합, SPICE 모델, 풋프린트 필터 불일치다. 136개 위치의 심볼 핀과 풋프린트 패드 번호 집합을 확인했다. U5의 EN 공유와 STRAP8 송신은 유지한다. [PCB 배선과 DRC](pcb.md), [부품별 미해결 항목](footprints.md)을 함께 확인한다.
