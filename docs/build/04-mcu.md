# 04 · MCU 시트 확인

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

v1.1-dev 기준. 원본은 `sheets/mcu.kicad_sch`, 전체 핀 번호는 [wiring](../wiring.md)이다.

U3 ESP-12F의 KiCad 번호에 맞춘 `DPLinkGate:ESP-12F_KiCadPins`를 사용한다. VCC8/GND15, RXD21/TXD22다. 원래 EasyEDA 9~16 측면 패드는 KiCad 15~22이며 하단 17~22는 KiCad 9~14다. 실물 위치를 유지하면서 번호를 바꿨다.

- GPIO5(20)=AUX_EN, GPIO4(19)=HPD_EN.
- GPIO13(7)=USER_BTN, GPIO12(6)=R18→LED3.
- EN3/GPIO0(18)/GPIO2(17)는 10k 풀업, GPIO15(16)는 10k 풀다운.
- RST1은 NC 유지. SW2는 EN에 연결되며 RST 핀을 직접 누르지 않는다.
- VCC에 C7 100nF/C8 10uF, EN에 C11 1uF.

## 교차 결합 자동 다운로드

Q1/Q2는 JSCJ MMBT2222A 1P, 1=B / 2=E / 3=C다.

| 부품 | B1 | E2 | C3 |
|---|---|---|---|
| Q1 | RTS → R15 1k | DTR | GPIO0 |
| Q2 | DTR → R16 1k | RTS | EN |

DTR/RTS가 같은 전압이면 두 트랜지스터가 EN/GPIO0를 당기지 않는 구조다. DTR LOW/RTS HIGH는 GPIO0 LOW, 반대 조합은 EN LOW다. C11은 EN 상승 지연을 만든다. 실제 esptool·OS 드라이버·USB 전원 인가 시퀀스는 아직 시험하지 않았다.

## LED

LED1=전원 황록, LED2=GPIO2 LOW 점등(청색), LED3=GPIO12 HIGH 점등(황색). LED2는 3.3V에서 청색 LED 순방향 전압 여유가 작으므로 밝기와 부트 스트랩 전압을 측정한다. 펌웨어의 연결 상태 표시나 버튼 토글 동작은 구현되어 있지 않다.

앞면 실크는 LED1=PWR, LED2=IO2, LED3=IO12다. IO 표시는 실제 GPIO 연결을 뜻하며 펌웨어의 상태 의미를 정하지 않는다. LED2/3 부품 번호는 조립용 F.Fab에 남긴다.
2026-09-20 독립 원가 절감 비교본(공개본 제외)은 C11을 같은 0603·1µF ±10%·X5R의 Samsung CL10A105KB8NNNC(50V)로 변경했다. 루트 원본은 기존 C11을 유지한다. 명목 EN RC와 핀 연결은 동일하며 실효 용량·자동 다운로드는 실물 시험 대상이다.
