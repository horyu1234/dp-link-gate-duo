# LGD-DP2 D08 · 메인 링크와 AUX·HPD 분리

2026-12-26 · **제작 보류** · [D07 기록](revision-d07.md) · [후보 비교](u1-alternatives.md) · [회로도](../../duo/link-gate-duo.kicad_sch) · [PCB](../../duo/link-gate-duo.kicad_pcb) · [BOM](bom.csv)

## 회로와 제어

[TMUXHS4412 표 4-1, 6-1](https://www.ti.com/lit/ds/symlink/tmuxhs4412.pdf)과 [TMUX1574 PW 핀표, 표 1](https://www.ti.com/lit/ds/symlink/tmux1574.pdf)에 따라 U1은 메인 링크 4쌍을, U7은 AUX±와 HPD를 전환한다. U2는 모니터 HPD를 독립 개방한다. U1.42에 R31 4.7kΩ 풀다운을 추가했고 U7에는 C17 100nF를 추가했다. 미사용 U7 채널 4는 세 단자 모두 접지했다. [핀 대응표](wiring.md)를 참조한다.

**GPIO0의 극성이 D07과 반대다.** R2 1kΩ을 V3V3에 연결해 리셋 시 MUX_PD HIGH를 유도한다. J4.4의 실크는 PD다. 정상 전원에서 목표로 한 상태는 다음과 같다.

| 상태 | MUX_PD (U1.18, U7.15) | SEL_RC (U1.17, U7.1) | HPD_EN (GPIO3) |
|---|---|---|---|
| OFF | HIGH | 무관 | LOW |
| PC 1 | LOW | LOW | HIGH |
| PC 2 | LOW | HIGH | HIGH |

[전환 순서](behavior.md)는 HPD_EN LOW → U2 개방 확인 → MUX_PD HIGH → SEL_B 변경과 SEL_RC 안정 → MUX_PD LOW → AUX 준비 후 HPD_EN HIGH다. 전원 상승·하강과 리셋 중의 순서는 실측해야 한다. 펌웨어는 포함하지 않는다.

## PCB와 검사 범위

- U1은 RUA0042A WQFN을 90° 회전했다. DA와 DB가 한 쌍씩 교대로 나와 기존 포트 위치에서 교차를 피하도록 A의 8개 신호만 선당 비아 2개로 지정했다. 이전 0개 조건으로는 8개 위반이다. B와 C는 F.Cu 전용, 비아 0개다. AUX는 선당 2개를 유지했다. 25mm 및 쌍내 0.127mm 상한과 검사 심각도는 유지했다.
- [배선 검사](pcb.md)에서 메인 링크 최장 24.9806mm, 최대 쌍내 차이 0.0063mm, AUX 최대 차이 0.0464mm다. 평면 검사는 자체 비아의 반경 0.480mm 내 공백만 허용한다. 비아 수직 길이와 칩 내부 지연은 선 길이 합계에 포함하지 않는다. 케이스 기준 DXF 재생성 결과는 기존 파일과 동일하다.
- KiCad 10.0.9에서 단일 루트 페이지 1, 119개 위치, 102개 넷, 415개 핀과 BOM, 심볼·패드 번호 집합 및 인스턴스 경로를 대조했다. ERC 오류·경고·제외 0건, 영역 재채움 및 저장 후 DRC 오류·경고·제외 0건, 미연결과 회로도 차이 0건이다. 기존 기본 무시 항목은 [ERC](wiring.md)와 [DRC](pcb.md)에 기록했다.
- CLI PDF 출력에서 U1·U7과 R31·C17의 배치를 확인했다. 편집기 창 접근 오류로 GUI 저장·재열기와 자동 복구 알림 유무는 확인하지 못했다. 이전 회로도가 편집기에 남아 있으면 디스크의 D08을 다시 불러온 후 작업한다.

## 제작 전 확인 사항

1. U1의 PD HIGH 누설 한계는 VCC=0V의 IOFF 보증으로 사용할 수 없다. 외부 기기가 켜진 상태에서 무전원 단자 허용 전압과 역급전 한계를 TI에 확인한다. U7의 IPOFF ±2µA는 VDD=0V, VS=0~3.6V, VD=0V 조건이다. 반대 방향과 전원 과도 구간은 별도 확인한다.
2. U1의 3.3V 동작 공통모드 0~1.8V와 차동 1.8Vpp 조건, 양측 AC 결합 시 §6.3.2 바이어스를 실제 소스·싱크와 대조한다. 외부 바이어스와 AC 결합을 추가하지 않았다. A 경로의 비아 및 리턴 경로, U1 전원 디커플링 루프, D9~32와 케이블 두 개를 포함한 삽입 손실·반사·아이 마진을 검토한다.
3. 제조사 적층·임피던스·슬롯, U1 핀 1 방향과 EP 스텐실, U7 실장 방향, 전원과 열 여유를 확인한다. [실물 시험](validation.md)에서 두 입력의 4K60·HBR3, OFF·리셋·무전원, HPD IRQ, 역급전과 ESD를 검증한다. 발주용 출력은 만들지 않았다.

## JLCPCB 재고

2026-12-26 12:47 KST 공개 상세 페이지의 해외 재고 표시값이다. 109개 실장 위치의 38개 품번을 MPN과 대조했다. 관측용 DNP 10개 위치는 제외했다. 10장 순소요량 기준이며 공정 손실, 예약 재고, 실장 가능 공정과 실제 주문 시점의 가용 수량은 별도다.

| JLCPCB | MPN | 10장 필요량 | 조회 재고 |
|---|---|---:|---:|
| [C2761456](https://jlcpcb.com/partdetail/C2761456) | 3VD51203-3D6A-7H | 30 | 177 |
| [C1972949](https://jlcpcb.com/partdetail/C1972949) | TPD1E01B04DPLR | 240 | 8,343 |
| [C2886894](https://jlcpcb.com/partdetail/C2886894) | TL3342F260QG | 50 | 2,106 |
| [C434837](https://jlcpcb.com/partdetail/C434837) | VLS5045EX-6R8M | 10 | 1,616 |
| [C1972959](https://jlcpcb.com/partdetail/C1972959) | TPD2E2U06DRLR | 40 | 11,101 |
| [C2977801](https://jlcpcb.com/partdetail/C2977801) | TMUXHS4412IRUAR | 10 | 2,819 |
| [C719745](https://jlcpcb.com/partdetail/C719745) | AQY212GS | 10 | 3,522 |
| [C5215918](https://jlcpcb.com/partdetail/C5215918) | THVD1406DR | 10 | 4,084 |
| [C205990](https://jlcpcb.com/partdetail/C205990) | TPS22810DBVR | 10 | 7,170 |
| [C2071868](https://jlcpcb.com/partdetail/C2071868) | AP63200WU-7 | 10 | 8,205 |
| [C474893](https://jlcpcb.com/partdetail/C474893) | KF350-3.5-3P | 10 | 10,194 |
| [C2673443](https://jlcpcb.com/partdetail/C2673443) | TMUX1574PWR | 10 | 15,553 |
| [C284931](https://jlcpcb.com/partdetail/C284931) | LTST-C170KFKT | 10 | 16,016 |
| [C2934560](https://jlcpcb.com/partdetail/C2934560) | ESP32-C3-WROOM-02-N4 | 10 | 16,643 |
| [C22930](https://jlcpcb.com/partdetail/C22930) | 0603WAF1963T5E | 10 | 27,032 |
| [C48260](https://jlcpcb.com/partdetail/C48260) | TPD1E10B06DPYR | 70 | 228,472 |
| [C1636](https://jlcpcb.com/partdetail/C1636) | 0603CG102J500NT | 10 | 34,101 |
| [C19224](https://jlcpcb.com/partdetail/C19224) | PESD5V0S1BA,115 | 30 | 106,704 |
| [C98221](https://jlcpcb.com/partdetail/C98221) | LTST-C170KGKT | 20 | 78,557 |
| [C883129](https://jlcpcb.com/partdetail/C883129) | BSMD1206-100-6V | 10 | 61,338 |
| [C151296](https://jlcpcb.com/partdetail/C151296) | SMF5.0A | 10 | 72,411 |
| [C165948](https://jlcpcb.com/partdetail/C165948) | TYPE-C-31-M-12 | 10 | 193,021 |
| [C431540](https://jlcpcb.com/partdetail/C431540) | MSK12C02 | 10 | 215,033 |
| [C23221](https://jlcpcb.com/partdetail/C23221) | 0603WAF6202T5E | 10 | 259,046 |
| [C107086](https://jlcpcb.com/partdetail/C107086) | CC0603KRX7R9BB273 | 10 | 310,005 |
| [C12891](https://jlcpcb.com/partdetail/C12891) | CL31A226KAHNNNE | 30 | 1,760,363 |
| [C17909](https://jlcpcb.com/partdetail/C17909) | 1206W4F1200T5E | 10 | 689,347 |
| [C1635](https://jlcpcb.com/partdetail/C1635) | 0603CG101J500NT | 10 | 803,863 |
| [C22935](https://jlcpcb.com/partdetail/C22935) | 0603WAF1004T5E | 60 | 5,342,890 |
| [C22828](https://jlcpcb.com/partdetail/C22828) | 0603WAF1800T5E | 10 | 1,998,662 |
| [C1592](https://jlcpcb.com/partdetail/C1592) | CL10A105KO8NNNC | 20 | 5,852,059 |
| [C23345](https://jlcpcb.com/partdetail/C23345) | 0603WAF220JT5E | 20 | 5,901,481 |
| [C14663](https://jlcpcb.com/partdetail/C14663) | CC0603KRX7R9BB104 | 70 | 31,019,012 |
| [C21190](https://jlcpcb.com/partdetail/C21190) | 0603WAF1001T5E | 70 | 31,243,768 |
| [C23186](https://jlcpcb.com/partdetail/C23186) | 0603WAF5101T5E | 20 | 11,741,244 |
| [C25804](https://jlcpcb.com/partdetail/C25804) | 0603WAF1002T5E | 90 | 54,189,536 |
| [C15850](https://jlcpcb.com/partdetail/C15850) | CL21A106KAYNNNE | 10 | 9,502,421 |
| [C23162](https://jlcpcb.com/partdetail/C23162) | 0603WAF4701T5E | 10 | 21,447,321 |
