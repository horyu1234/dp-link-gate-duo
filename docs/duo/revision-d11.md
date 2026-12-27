# LGD-DP2 D11 · U1 변경과 5장 시제품 조달 검토

2026-12-26 · **제조 승인 보류** · [D10 이력](revision-d10.md) · [BOM](bom.csv) · [핀 연결](wiring.md) · [PCB](pcb.md) · [시험 계획](validation.md)

## U1 확보

- [JLCPCB C43693991](https://jlcpcb.com/partdetail/C43693991)의 TMUXHS4612RETT는 조회 시 해외 재고 5개다. 5장에 5개가 필요해 실장 손실이나 교체 여유가 없다. 사전 주문 가능 수량 4개는 합산하지 않았다. 장당 38종 118개, 5장 590개 중 나머지 37종은 공개 재고 기준 순수 소요량을 충족했다. 재고 예약과 실장 손실분 확인은 미완료다.
- 예비 5개를 포함해 총 10개로 [JLCPCB Global Sourcing](https://jlcpcb.com/help/article/how-to-use-jlcpcb-global-sourcing-parts-service) 견적을 권장한다. [Mouser의 TMUXHS4612IRETR](https://www.mouser.com/en/ProductDetail/Texas-Instruments/TMUXHS4612IRETR?qs=7%2F6SraaimPR93pTyHZhIDg%3D%3D)는 조회 시 2,226개다. 외부 재고이며 JLCPCB의 구매 가능 여부, 최소 주문량, 납기와 가격은 미확정이다.
- [TI 데이터시트 및 주문표](https://www.ti.com/lit/ds/symlink/tmuxhs4612.pdf)에서 RETT·RETR과 IRETT·IRETR은 모두 RET0040A 40핀이다. I형은 −40~125°C, 기본형은 0~105°C이며 T와 R의 릴 수량은 각각 250개와 3,000개다. 외부 조달 확정 시 실제 주문형번과 JLCPCB 코드를 회로도·PCB·BOM에 함께 반영한다. 현재는 RETT를 유지한다.

## 회로와 펌웨어

U1에 메인 링크, AUX와 HPD 선택을 통합하고 U7을 제거했다. U2는 HPD를 독립 차단한다. 양단의 메인 링크 P/N을 함께 뒤집어 포트 간 극성을 유지했다. GPIO0은 HIGH에서 연결하며 R2 1kΩ이 기본 LOW를 만든다. J4.4는 EN0이다. 전환 시 HPD_EN을 내리고 U2가 열린 뒤 MUX_EN을 내린다. SEL_RC를 LOW(A) 또는 HIGH(B)로 안정시킨 뒤 MUX_EN을 올리고 AUX 준비 후 HPD_EN을 올린다. [전환 절차](behavior.md)를 따른다.

TI §7.3은 무전원 보호를 명시한다. §5.5의 데이터 핀 누설 규격은 VCC=0V, 공통단 3.3V 풀업, A/B 접지 조건에서 −20~100µA다. 보드 전체의 역급전이 0이라는 보장은 없다. D40은 바이어스 회로에서 V3V3로 흐르는 전류를 제한한다. R40·R31 분압과 C17을 적용하고 공통단 8선에 R32~39를 연결했다. 무부하 근삿값은 (3.3V−VF)/2다.

## 검사 결과와 남은 조건

- KiCad CLI 10.0.9에서 단일 루트 128개 위치, 417핀, 96넷을 대조했다. ERC와 영역 재채움 후 DRC의 오류·경고는 각각 0건이며 미연결·회로도 불일치도 0건이다. 기본 무시 항목은 ERC 4종, DRC 5종이다. CLI PDF 렌더링은 확인했으나 GUI 창 접근 오류로 저장·재열기 시 자동 복구 유무는 미확인이다.
- 메인 링크는 전부 F.Cu, 비아 0개, 최장 22.904mm, 쌍 내 최대 길이 차 0.036mm 이하다. AUX는 선당 비아 2개이며 길이 차와 별개로 쌍이 벌어진 구간의 신호 품질 검토가 필요하다. 케이스 DXF는 동일하다.
- TI §5.1·§5.3의 데이터 핀 대지 전압 0~3.6V와 절대 최대 차동 전압 |VP−VN| 0.8V를 확인한다. 공통단 바이어스는 비선택·차단된 PC 쪽 핀에 전달되지 않는다. 양단 AC 결합, 음전압, 전원 상승·하강, 케이블별 역급전과 누설을 실측한다. 펌웨어와 4K60·HBR3 시험도 남아 있다.
- RET 0.4mm 피치, 노출 패드 1.7×4.5mm의 스텐실과 접합, 완성 두께 1.60±0.05mm, 슬롯과 DP 100Ω·USB 90Ω 스택업은 제조사 확인이 필요하다. D10 제조 파일을 재사용하지 않는다. D11 발주용 출력은 생성하지 않았다.
