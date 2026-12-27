# LGD-DP2 D06 JLCPCB 실장 부품 재고

2026-12-26 10:07 KST 조회 · D06 당시 BOM 기준 · [교체 후 D07 재고](revision-d07.md) · [제작 보류 조건](revision-d06.md)

**10장 예시 기준 33종 중 30종은 수량 충족, 2종은 품절, 1종은 부족하다.** U1과 U4는 재고가 없고 SW1~SW5는 1개만 있어 한 장도 완전 실장할 수 없다. J1~J3은 10장에 30개가 필요하며 공개 재고는 177개다.

## 품번별 수량

각 링크의 JLCPCB 공개 상세 페이지에서 재고 수량(`overseasStockCount`)과 재고 유무(`InStock` 또는 `OutOfStock`)를 대조했다. 사전판매 수량과 LCSC 유통 재고는 합산하지 않았다. 필요량은 실장 순수량이며 최소 주문량과 공정 손실분은 제외했다. 장당 소요량 대비 재고가 적은 순서로 정렬했다.

| JLCPCB | 제조사 품번 | 위치 | 장당 | 10장 | 공개 재고 | 10장 판정 |
|---|---|---|---:|---:|---:|---|
| [C3656515](https://jlcpcb.com/partdetail/C3656515) | HD3SS214ZXHR | U1 | 1 | 10 | 0 | 10개 부족 |
| [C780769](https://jlcpcb.com/partdetail/C780769) | AP63203WU-7 | U4 | 1 | 10 | 0 | 10개 부족 |
| [C2886898](https://jlcpcb.com/partdetail/C2886898) | TL3342F160QG | SW1, SW2, SW3, SW4, SW5 | 5 | 50 | 1 | 49개 부족 |
| [C2761456](https://jlcpcb.com/partdetail/C2761456) | 3VD51203-3D6A-7H | J1, J2, J3 | 3 | 30 | 177 | 충족 |
| [C1972949](https://jlcpcb.com/partdetail/C1972949) | TPD1E01B04DPLR | D9, D10, D11, D12, D13, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, D27, D28, D29, D30, D31, D32 | 24 | 240 | 8,373 | 충족 |
| [C1972959](https://jlcpcb.com/partdetail/C1972959) | TPD2E2U06DRLR | D2, D3, D4, D5 | 4 | 40 | 11,150 | 충족 |
| [C719745](https://jlcpcb.com/partdetail/C719745) | AQY212GS | U2 | 1 | 10 | 3,522 | 충족 |
| [C5215918](https://jlcpcb.com/partdetail/C5215918) | THVD1406DR | U5 | 1 | 10 | 4,115 | 충족 |
| [C205990](https://jlcpcb.com/partdetail/C205990) | TPS22810DBVR | U6 | 1 | 10 | 7,176 | 충족 |
| [C307876](https://jlcpcb.com/partdetail/C307876) | VLS5045EX-4R7M | L1 | 1 | 10 | 7,624 | 충족 |
| [C474893](https://jlcpcb.com/partdetail/C474893) | KF350-3.5-3P | J6 | 1 | 10 | 10,209 | 충족 |
| [C284931](https://jlcpcb.com/partdetail/C284931) | LTST-C170KFKT | LED3 | 1 | 10 | 16,016 | 충족 |
| [C2934560](https://jlcpcb.com/partdetail/C2934560) | ESP32-C3-WROOM-02-N4 | U3 | 1 | 10 | 16,650 | 충족 |
| [C48260](https://jlcpcb.com/partdetail/C48260) | TPD1E10B06DPYR | D33, D34, D35, D36, D37, D38, D39 | 7 | 70 | 228,636 | 충족 |
| [C1636](https://jlcpcb.com/partdetail/C1636) | 0603CG102J500NT | C15 | 1 | 10 | 34,121 | 충족 |
| [C19224](https://jlcpcb.com/partdetail/C19224) | PESD5V0S1BA,115 | D6, D7, D8 | 3 | 30 | 106,745 | 충족 |
| [C98221](https://jlcpcb.com/partdetail/C98221) | LTST-C170KGKT | LED1, LED2 | 2 | 20 | 78,737 | 충족 |
| [C883129](https://jlcpcb.com/partdetail/C883129) | BSMD1206-100-6V | F1 | 1 | 10 | 61,438 | 충족 |
| [C151296](https://jlcpcb.com/partdetail/C151296) | SMF5.0A | D1 | 1 | 10 | 72,433 | 충족 |
| [C165948](https://jlcpcb.com/partdetail/C165948) | TYPE-C-31-M-12 | J5 | 1 | 10 | 193,272 | 충족 |
| [C431540](https://jlcpcb.com/partdetail/C431540) | MSK12C02 | SW6 | 1 | 10 | 215,066 | 충족 |
| [C107086](https://jlcpcb.com/partdetail/C107086) | CC0603KRX7R9BB273 | C14 | 1 | 10 | 310,235 | 충족 |
| [C12891](https://jlcpcb.com/partdetail/C12891) | CL31A226KAHNNNE | C7, C10, C11 | 3 | 30 | 1,764,230 | 충족 |
| [C17909](https://jlcpcb.com/partdetail/C17909) | 1206W4F1200T5E | R19 | 1 | 10 | 690,717 | 충족 |
| [C22935](https://jlcpcb.com/partdetail/C22935) | 0603WAF1004T5E | R22, R23, R24, R25, R26, R27 | 6 | 60 | 5,346,636 | 충족 |
| [C22828](https://jlcpcb.com/partdetail/C22828) | 0603WAF1800T5E | R20 | 1 | 10 | 1,998,742 | 충족 |
| [C1592](https://jlcpcb.com/partdetail/C1592) | CL10A105KO8NNNC | C5, C13 | 2 | 20 | 5,857,995 | 충족 |
| [C23345](https://jlcpcb.com/partdetail/C23345) | 0603WAF220JT5E | R16, R17 | 2 | 20 | 5,898,419 | 충족 |
| [C21190](https://jlcpcb.com/partdetail/C21190) | 0603WAF1001T5E | R2, R10, R11, R12, R18, R21, R28 | 7 | 70 | 31,278,472 | 충족 |
| [C14663](https://jlcpcb.com/partdetail/C14663) | CC0603KRX7R9BB104 | C1, C2, C4, C8, C9, C12 | 6 | 60 | 31,045,947 | 충족 |
| [C23186](https://jlcpcb.com/partdetail/C23186) | 0603WAF5101T5E | R14, R15 | 2 | 20 | 11,745,277 | 충족 |
| [C25804](https://jlcpcb.com/partdetail/C25804) | 0603WAF1002T5E | R1, R3, R4, R5, R6, R7, R8, R9, R13 | 9 | 90 | 54,297,910 | 충족 |
| [C15850](https://jlcpcb.com/partdetail/C15850) | CL21A106KAYNNNE | C3 | 1 | 10 | 9,504,121 | 충족 |

## 발주 전 확인

- KiCad CLI 10.0.9로 [D06 회로도](../../duo/link-gate-duo.kicad_sch)에서 추출한 넷리스트와 BOM의 참조번호·제조사·MPN·품번·DNP를 대조했다. [PCB](../../duo/link-gate-duo.kicad_pcb)의 참조번호와 풋프린트도 일치했다. 113개 위치 중 J4와 TP1~TP9는 미실장이다. 실장 대상 103개 모두 JLCPCB 품번별 MPN과 일치했다.
- 부족한 3종은 동일 MPN으로 [JLCPCB 글로벌 소싱](https://jlcpcb.com/help/article/how-to-use-jlcpcb-global-sourcing-parts-service) 견적과 입고일을 확인한다. SW1~SW5는 남은 1개를 확보하지 않았다면 50개 전체를 기준으로 견적을 받는다.
- 공개 재고는 예약되지 않았다. 실제 주문 수량으로 BOM 매칭과 손실분 포함 가용 수량을 다시 확인한다. J6는 수작업 납땜(`manualWeld`)으로 분류되어 후삽 공정과 비용을 확인해야 한다. 실장 승인과 제조 수율은 별도 검토 대상이다.

## 부족 품번 3종의 대체 후보

2026-12-26 10:10~10:12 KST · 공개 재고 재조회. 아래는 설계 검토용 후보이며 이후 D07에 적용했다.

| 위치 | 후보 | 10장 순수량 | JLCPCB 재고 | 적용 범위 |
|---|---|---:|---:|---|
| SW1~SW5 | E-Switch TL3342F260QG | 50 | [2,116](https://jlcpcb.com/partdetail/C2886894) | 기존 PCB 사용 가능, 조작력 증가 |
| U4 | Diodes AP63200WU-7 | 10 | [8,242](https://jlcpcb.com/partdetail/C2071868) | FB 분압 회로 추가, L1 재선정과 전원부 배선 변경 |
| U1 | Diodes PI3WVR13412ZHEX | 10 | [3,459](https://jlcpcb.com/partdetail/C2150846) | 42핀 TQFN으로 변경, 제어와 고속 신호 재설계 |

### SW1~SW5

[160gf 도면](https://configured-product-images.s3.amazonaws.com/2D/specs/TL3342F160QG.pdf)과 [260gf 도면](https://configured-product-images.s3.amazonaws.com/2D/specs/TL3342F260QG.pdf)의 권장 랜드 외곽 8.0×4.8mm, 안쪽 간격 4.6×2.8mm와 접점 배열은 같다. D06의 1.7×1.0mm 패드 중심은 ±3.15mm, ±1.90mm다. 제조사 3·4와 1·2가 각각 한 행으로 연결되며 KiCad는 행별로 같은 패드 번호를 쓴다. 90° 회전을 피한다. 높이 1.50mm, 스트로크 0.25mm, 누름부 지름 2mm는 유지된다. 명목 작동력이 62.5% 커지므로 [케이스](../../mechanical/README.md)의 키 복귀와 누름감을 시험한다.

### U4

고정 3.3V [AP63203QWU-7](https://jlcpcb.com/partdetail/C5248536)은 조회 시 0개였다. [AP63200 계열 데이터시트 핀 설명 및 표 1](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf#page=13)의 핀 순서 1~6은 FB, EN, VIN, GND, SW, BST로 D06과 같다. **AP63200에 현재 FB 직결을 유지하면 출력 목표가 0.8V가 된다.** 1번을 V3V3에서 분리하고 다음 값을 검토한다.

- V3V3–FB [196kΩ C22930](https://jlcpcb.com/partdetail/C22930) 27,132개, FB–GND [62kΩ C23221](https://jlcpcb.com/partdetail/C23221) 259,286개. 명목 출력은 0.8 × (1 + 196/62) ≈ 3.329V다. 상단 저항 병렬 [100pF C1635](https://jlcpcb.com/partdetail/C1635) 804,043개는 과도 응답 조정용이다.
- 스위칭 주파수가 1.1MHz에서 500kHz로 바뀐다. 표 1의 6.8µH 후보 [VLS5045EX-6R8M C434837](https://jlcpcb.com/partdetail/C434837)는 1,616개다. 기존 4.7µH의 대체 적용 전 포화전류와 발열, C10/C11 각 22µF의 유효 용량, 출력 공차와 기동 및 부하 과도 응답을 검증한다.

### U1

[TI HD3SS214IZXHR](https://www.ti.com/lit/ds/symlink/hd3ss214.pdf)는 같은 ZXH 50볼의 산업용 온도 등급이지만 [C3656533](https://jlcpcb.com/partdetail/C3656533)은 0개였다. D06을 유지하려면 원품 또는 이 등급의 별도 조달을 우선 검토한다.

[PI3WVR13412 제품 요약서](https://www.diodes.com/assets/Databriefs/PI3WVR13412-Product-Brief.pdf)는 3.3V ±10%, DP 1.4 HBR3 8.1Gbps 4레인 2:1, AUX 및 HPD 경로를 명시한다. 3.5×9mm TQFN-42로 기존 5×5mm BGA와 호환되지 않는다. 공개 요약서만으로는 핀별 동작을 확정할 수 없다. 전체 데이터시트에서 GPU_SEL·OE·DDC/AUX_HPD_SEL 진리표, 비선택 HPD와 무전원 시 누설 및 정격을 확인한 후 U2 개방 제어와 리셋 순서를 검토한다. 새 랜드와 차동 배선을 설계하고 두 입력의 AUX·HPD·HBR3를 검증해야 한다.
