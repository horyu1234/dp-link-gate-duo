# 00 · 현재 프로젝트 열기

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

이 가이드는 기존 회로도의 확인·유지보수 순서다. 빈 프로젝트를 새로 만드는 절차가 아니다. 연결 기준은 `.kicad_sch`와 추출 넷리스트이며 문서를 따라 회로를 자동 변경하지 않는다.

1. KiCad에서 `dp-link-gate-hw.kicad_pro`를 연다.
2. 루트 `dp-link-gate-hw.kicad_sch`에서 Power, DP_Passthrough, AUX_HPD_Switch, MCU, Buttons의 5개 하위 시트를 확인한다.
3. 현재 회로도 안에 캐시된 심볼과 [wiring.md](../wiring.md)를 대조한다. 라이브러리 갱신은 핀·패드 번호가 바뀔 수 있으므로 별도로 검토한다.
4. [부품/라이브러리 확인](lcsc-import.md)에서 Value·심볼·지정 풋프린트 불일치를 먼저 읽는다.
5. [검토 기록](../schematic-review.md)의 명령으로 넷리스트와 ERC를 임시 경로에 출력한다.

전원 `+5V_USB`, `+3V3`, `GND`는 글로벌 넷이다. 시트 간 신호는 루트의 동일 이름 로컬 라벨과 계층 핀으로 연결된다. 별도 펌웨어 프로젝트나 USB 명령 구현은 이 저장소에 없다.

다음: [Power](01-power.md).
