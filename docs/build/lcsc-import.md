# 현재 부품과 라이브러리 확인

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

v1.1-dev는 [LCSC 선정표](../parts/lcsc-selection.csv)의 제조사/MPN을 회로도 필드에 지정한다. 조회 재고는 예약 재고가 아니며 JLCPCB 계정의 실장 재고와도 다르다. [v1.1 기록](../revision-v1.1.md)에 릴레이를 포함한 실장 지원 페이지와 주문 시점 재고 확인을 구분했다.

| 대상 | 심볼/물리 패드 확인 |
|---|---|
| U1 | TI RSE0010A, UQFN 1.5×2mm/0.5mm. 표준 Texas_UQFN-10 패턴 |
| U5 | AP63203WU-7 TSOT26: FB1/EN2/VIN3/GND4/SW5/BST6. AP63200 가변형과 혼동 금지 |
| L1 | TDK VLS5045EX-4R7M: 비극성 1/2, 5×5×4.5mm, 권장 1.5×4mm 랜드 2개/안쪽 간격 2.1mm |
| C2/C3/C6 | CL31A226KAHNNNE, 22µF/25V X5R/1206. 동작 바이어스 유효 용량은 별도 확인 |
| U4 | CH340C SOP16. 1 GND/2 TXD/3 RXD/4 V3/5 D+/6 D−/13 DTR/14 RTS/15 R232/16 VCC |
| U3 | 실제 모듈 외형 유지, EasyEDA 측면 9~16→KiCad15~22, 하단17~22→9~14 |
| Q1/Q2 | JSCJ C8512: 1 B/2 E/3 C. 다른 제조사 MMBT2222A 대체 시 재확인 |
| D1 | TPD2E2U06DRLR: 3 IO1/5 IO2/4 GND/1·2 NC |
| D2/D3 | D2 양방향 SOD323, D3 단방향 SMF5.0A K1/A2 SOD123FL |
| K1/K2 | Panasonic TQ2SA-5V. 코일1/10, NC2/9, COM3/8, NO4/7 |
| J3 | HRO TYPE-C-31-M-12, 표준 같은 이름의 풋프린트 |

공개본에서는 아래 별도 라이브러리와 테이블, 모델을 제외했다. 원본 프로젝트에 `sym-lib-table`, `fp-lib-table`, `libraries/DPLinkGate.kicad_sym`, `libraries/DPLinkGate.pretty`, `libraries/DPLinkGate.3dshapes`를 포함했다. 기존 EasyEDA에서 가져온 DP/릴레이/모듈의 모델을 프로젝트 경로로 보관한다. 3D 모양은 제조사 치수 도면의 대체 근거가 아니다. 표준 심볼·풋프린트는 KiCad 10 설치를 요구한다.

후속 수정에서 `DPLinkGate:TQ2SA_Panasonic`을 적용했다. Panasonic SA 권장 패드 1.0×2.94mm, 행 중심 9.56mm, 열 피치 2.54mm와 핀 1/10·2/9·3/8·4/7을 대조했다. 과거 임포트의 1.2×3.3mm / 10.16mm 랜드는 현재 사용하지 않는다. 풋프린트 속성도 SMD로 정정했으며 위치 출력에 K1/K2가 포함됨을 확인했다. 3D 모델 이름의 3V 표기는 전기 정격의 출처가 아니다.

## 부품을 바꿀 때

1. 제조사 데이터시트에서 실제 핀 번호, 내부 연결, 패키지 치수, 권장 패드를 확인한다.
2. 심볼 이름·Value·MPN·LCSC·풋프린트 번호를 각각 비교한다. 임포트 성공을 정확성으로 간주하지 않는다.
3. 회로도 변경 후 루트 넷리스트, ERC, PCB 동기화와 실제 패드 기능을 확인한다.
4. zone refill DRC, 양면 실장 방향, paste/mask와 기구를 검사한다.
5. BOM/CPL 매칭 화면에서 제조사 번호와 재고·실장 가능 공정을 재확인한다. 과거 `production/20260604/`를 덮어쓰지 않는다.
