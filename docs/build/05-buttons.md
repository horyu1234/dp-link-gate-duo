# 05 · Buttons 시트 확인

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

원본: `sheets/buttons.kicad_sch`. `Switch:SW_Push` 심볼 3개이며 각 심볼은 두 전기적 핀을 갖는다. 지정 풋프린트는 `Button_Switch_SMD:SW_SPST_TL3342`다.

| Ref / Value | 핀 1 | 핀 2 | MCU 측 풀업 |
|---|---|---|---|
| SW1 / BOOT | ESP_GPIO0, U3.18 | GND | R7 10kΩ → +3V3 |
| SW2 / EN | ESP_EN, U3.3 | GND | R6 10kΩ → +3V3 |
| SW3 / USER | USER_BTN, U3.7 | GND | R10 10kΩ → +3V3 |

눌렀을 때 해당 신호가 GND에 연결된다. 풀업은 MCU 시트에 있고 Buttons 시트에는 없다. SW2는 EN을 제어하며 U3.1 RST#는 NC다.

PCB의 사용자 표시에서는 SW2를 RESET으로 표기한다. 회로도의 Value=EN과 연결은 유지한다. BOOT/RESET/USER 기능명은 높이 1.2mm로 통일하고, SW1~3 부품 번호는 조립용 F.Fab에 둔다.

세 계층 라벨은 루트와 하위 시트 모두 `passive`로 저장되어 있다. 수동 접점의 연결을 나타내며 능동 출력 드라이버로 선언하지 않는다.

다음: [루트 연결과 ERC](06-root-erc.md).

2026-09-20 독립 원가 절감 비교본(공개본 제외)은 SW1~3를 XKB TS-1187A-B-A-B 전용 랜드로, C11을 CL10A105KB8NNNC로 변경했다. 연결은 원본과 동일하며 위 본문은 루트 원본 기준이다.
