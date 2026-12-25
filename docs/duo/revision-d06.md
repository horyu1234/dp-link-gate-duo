# LGD-DP2 D06 변경 및 제작 조건

2026-12-26 · **시제품 검토본, 발주 보류**

[D05 검토 결과](preflight-d05.md) · [회로도](../../duo/link-gate-duo.kicad_sch) · [PCB](../../duo/link-gate-duo.kicad_pcb) · [BOM](bom.csv) · [배선표](wiring.md) · [케이스](../../mechanical/README.md)

## 변경한 회로

- **HPD 개방 유지.** U2 AQY212GS 접점을 열었을 때 HPD에 외부 풀업·풀다운이 없다. R13은 제어선 전용이다. U1 내부 동작, 접점 누설, TVS와 케이블의 영향은 [전환 시험](behavior.md)에서 확인한다.
- **리셋 중 오선택 완화.** R2를 1kΩ으로 낮춰 OE를 빠르게 내린다. HIGH에서 명목 3.3mA를 소비한다. GPIO1에서 R28 1kΩ을 거쳐 U1 A1로 들어가며 R1 10kΩ과 C15 1nF는 이 입력에서 GND로 연결된다. 3.3V 구동 시 명목 HIGH 3.0V, 구동 중 시정수 약 0.91µs, 고임피던스에서 방전 시정수 약 10µs다. J4.3은 명령, C15.2는 실제 선택 입력이다. 이 지연은 OE가 먼저 내려가도록 돕는다. PhotoMOS 접점 개방 완료까지의 대기는 별도로 필요하다.
- **포트 종단.** [VESA DP 1.2 공개본 326쪽](https://glenwing.github.io/docs/DP-1.2.pdf#page=326)의 리셉터클 조건을 적용해 세 포트 13/14에 각각 독립 [1MΩ](https://www.lcsc.com/product-detail/C22935.html) R22~27을 넣었다. 19는 [커넥터 회로 예](https://www.mouser.com/datasheet/3/3667/1/SCH_TEBF0808_05_Default.pdf#page=27)를 참고해 공통 GND로 귀환한다. 20은 각각 NC다. 네이티브 DP 직결 전용이며 DP++와 포트 전원 의존 어댑터는 범위 밖이다. DP 1.4 적합성 인증은 남아 있다.
- **AUX 선택.** [TI HD3SS214 표 7-1](https://www.ti.com/lit/ds/symlink/hd3ss214.pdf#page=11)에서 AUX_SEL LOW인 두 행은 Dx_SEL에 따라 AUXA 또는 AUXB를 AUXC로 연결한다. HIGH 시 DDC가 선택될 수 있어 C2 볼은 GND를 유지했다. 응용 설명 8.2.3.2절과 차이가 있어 두 포트의 EDID·DPCD 확인과 TI 답변은 미결이다.
- **입력 내압과 기동.** [TPS22810DBVR](https://www.ti.com/lit/ds/symlink/tps22810.pdf#page=3) [C205990](https://jlcpcb.com/partdetail/TexasInstruments-TPS22810DBVR/C205990)의 DBV 1~6을 대조했다. VIN·EN/UVLO 절대최대는 20V로 D1 지정 펄스 클램프 9.2V보다 높다. QOD는 NC, CT는 [C14 27nF](https://www.lcsc.com/product-detail/C107086.html)를 통해 GND에 연결한다. AP63203과 D1, F1은 유지한다. 외부 안정화 5V만 사용한다. 지속 과전압 차단과 역전류 차단은 제공하지 않는다.
- [TI 표 2](https://www.ti.com/lit/ds/symlink/tps22810.pdf#page=17)에서 안정된 5V 입력 후 EN을 올린 조건의 10~90% 전형 상승시간은 2.245ms다. 이 기울기로 C7/C8 명목 22.1µF만 충전하면 평균 약 39mA다. 실제 VIN과 EN은 함께 오르며 벅과 Wi-Fi 부하가 있어 실측이 필요하다. 빠른 분리 시 VOUT ≤ VIN+0.3V 조건도 확인한다.

## PCB 및 조립 인수 조건

| 항목 | D06 설계 및 승인 조건 |
|---|---|
| U1 | 피치 0.50mm에 0.08mm 선을 통과시켜 구리 여유 0.10mm와 마스크 여유 0.09mm를 확보하도록 구리·페이스트 지름 0.22mm, 개구 0.24mm로 정했다. [TI 예시](https://www.ti.com/lit/ds/symlink/hd3ss214.pdf#page=26)보다 작은 프로젝트 랜드다. [JLCPCB 기준](https://jlcpcb.com/capabilities/pcb-capabilities)에 맞춰 ENIG와 LDI를 지정하고 CAM에서 임의 마스크 확장을 금지한다. |
| 스텐실 | [TI 면적비 지침](https://www.ti.com/lit/an/spraav2a/spraav2a.pdf#page=7)으로 원형 개구 면적비 d/(4t)는 100µm에서 0.55, 80µm에서 0.688이다. U1 구간 80µm 또는 동등한 전사 검증을 요구한다. 커넥터 납량, SPI 및 BGA X선 판독 기준까지 실장사 승인이 필요하다. |
| U3 | 0.30mm 열 홀 12개와 0.58mm 정사각형 창 9개의 최소 명목 여유 0.11mm. 창 면적 합은 2.9mm 정사각형의 약 36%다. 텐팅 또는 충전과 납량 및 열 접합을 확인한다. |
| 기구 | [부품 도면](footprints.md) 기준 완성 두께 1.60±0.05mm, DP 도금 슬롯 0.60×2.20 및 0.60×1.70mm, J6 완성 홀 1.05±0.05mm를 보드 Cmts.User에 명시했다. 일반 가공 공차로 대체하지 않는다. J5 실드도 삽입 시험한다. |
| 배선 | AUX 근처 GND 비아 2개를 추가해 최대 최근접 거리를 1.924에서 1.687mm로 줄였다. 메인 링크·USB 중심선의 기준면 공백 표본은 0개다. AUX 485개는 자체 비아 부근이다. DP 100Ω, USB 90Ω 목표는 공장 적층으로 검토한다. |
| 기구물 | 외곽과 조작부 위치 유지. 상판 중앙 문구·화살표와 하판 제작자·버전·제품명 삭제. 하판에는 전원 사양만 남겼다. 실제 플러그, 버튼 복귀, 나사와 단자대 접근은 초도품에서 확인한다. |

## 검증 기록 및 남은 위험

KiCad 10.0.9 단일 루트 페이지 1을 GUI에서 저장·재열기했다. 자동 복구 알림이 없었다. XML 113개 위치, 99넷, 396핀과 PCB 중복 번호 패드까지 대조했다. 실장 103개와 Top 좌표 103개, DNP 10개, 실장 후보 LCSC 코드 33종이다. J6은 후삽이며 좌표 원점이 1번 핀이다. 임시 Gerber와 드릴을 확인했다. 제조 파일은 발행하지 않았다.

[정적 검사](pcb.md#재검사)에서 ERC와 영역 재채움 DRC 오류·경고·제외, 미연결과 회로도 차이가 각각 0건이다. ERC 4종, DRC 5종의 기존 무시 설정은 유지했다. Fontconfig 및 독립 pcbnew 초기화 진단이 있었고 검사는 완료됐다. DXF는 기존과 동일하며 STEP 재입력 5개 솔리드, STL 5개 체적과 명목 간섭 검사를 통과했다.

발주 전에는 위 CAM·실장 조건, 실제 적층과 부품 수급, U1의 무전원 허용 범위를 확인한다. 펌웨어가 없으며 USB 절전, 상시 Wi-Fi 발열, 양쪽 PC의 실제 제거·복귀, HBR3, 시스템 ESD와 RS-485 리셋 중 오송신은 [시제품 시험](validation.md) 대상으로 남는다. OE LOW만으로 무전원 격리를 판정하지 않는다.
