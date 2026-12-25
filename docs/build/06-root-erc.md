# 06 · 루트 연결과 ERC

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

`dp-link-gate-hw.kicad_sch`의 다섯 하위 시트를 한 번에 내보낸다. AUX는 bidirectional, HPD는 모니터→GPU, UART_RX_ESP는 Power output/MCU input, UART_TX_ESP는 Power input/MCU output이다. Buttons는 passive다.

2026-09-19 v1.1-dev, KiCad CLI 10.0.6: **ERC 오류 0 / 경고 0**. 기존 미지정 핀 타입과 루트 그리드 이탈을 수정했다. 심각도 하향이나 제외를 추가하지 않았다.

[재현 명령](../schematic-review.md#reproduce)으로 넷리스트와 ERC JSON을 만들고 오류/경고/무시 검사를 직접 읽는다. PCB parity와 zone refill DRC도 따로 실행한다. ERC 0은 데이터시트 핀맵·실장·HBR3·무전원 우회 시험을 대신하지 않는다.
