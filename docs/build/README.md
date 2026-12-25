# 회로도 확인·유지보수 가이드

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

2026-09-20 저장된 KiCad 회로도를 기준으로 갱신했다. 이전의 빈 회로도 작성 절차와 예시 핀맵은 현재 시트의 확인 순서로 정리했다. 문서보다 실제 회로도·추출 넷리스트가 우선한다.

| 순서 | 문서 | 대상 |
|---:|---|---|
| 0 | [프로젝트 열기](00-start.md) | 원본과 검증 범위 |
| 1 | [Power](01-power.md) | USB-C, CH340C, AP63203 벅 |
| 2 | [DP Passthrough](02-dp-passthrough.md) | 4개 차동쌍, RETURN, NC |
| 3 | [AUX/HPD Switch](03-aux-hpd-switch.md) | U1/U2, 릴레이, 보호 |
| 4 | [MCU](04-mcu.md) | ESP, 교차 결합 NPN, LED2/3 |
| 5 | [Buttons](05-buttons.md) | BOOT/EN/USER |
| 6 | [루트와 ERC](06-root-erc.md) | 계층 연결 및 검사 |

[부품/라이브러리 확인](lcsc-import.md), [전체 배선](../wiring.md), [불일치와 검증 기록](../schematic-review.md)을 함께 참조한다. 기존 회로도는 완성된 파일로 존재하지만 제작 적합성과 실물 동작이 모두 확인되었다는 뜻은 아니다.
