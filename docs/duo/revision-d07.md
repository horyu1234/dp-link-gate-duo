# LGD-DP2 D07 부품 변경과 제작 조건

2026-12-26 · **정적 검사 통과, 제작 보류** · [이전 D06](revision-d06.md) · [재고 부족 기록](jlcpcb-stock-d06.md) · [최신 D08 기록](revision-d08.md) · [현재 BOM](bom.csv) · [회로도](../../duo/link-gate-duo.kicad_sch) · [PCB](../../duo/link-gate-duo.kicad_pcb)

## 교체 내역

- U1은 PI3WVR13412ZHEX다. [제품 요약서](https://www.diodes.com/assets/Databriefs/PI3WVR13412-Product-Brief.pdf)와 [AN1139 그림 1·4](https://www.diodes.com/assets/App-Note-Files/PI3WVR13412-DP1.4-HDMI2.0-Mux-Demux-Appnote-rev1.0.pdf)를 기준으로 [배선](wiring.md)을 변경했다. 2와 5를 SEL_RC에 함께 연결하고 25 OE를 MUX_EN으로 제어한다. 메인 링크 4쌍은 입력과 출력에서 모두 IC의 반대 극성 단자를 사용해 커넥터 간 극성을 유지했다. AUX 극성은 그대로다. U2는 공통 HPD를 개방한다.
- U4는 [AP63200WU-7](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf#page=13)이다. 500kHz 가변 출력용 표 1을 적용했다. R29 196kΩ, R30 62kΩ으로 명목 0.8 × (1 + 196/62) ≈ 3.329V다. C16 100pF는 R29와 병렬이다. L1은 [TDK VLS5045EX-6R8M](https://product.tdk.com/en/search/inductor/inductor/smd/info?part_no=VLS5045EX-6R8M) 6.8µH다. C7은 기존 22µF, C10/C11은 각 22µF를 유지했다.
- SW1~5는 [TL3342F260QG](https://configured-product-images.s3.amazonaws.com/2D/specs/TL3342F260QG.pdf)로 변경했다. 기존 접점과 랜드, 1.50mm 높이와 0.25mm 스트로크를 유지한다. 작동력은 160gf에서 260gf로 증가했다.

## 검증과 남은 조건

KiCad 10.0.9에서 단일 루트 페이지 1을 저장하고 다시 읽었다. 복구 알림은 없었다. 116개 위치, 395핀, 94넷을 대조했다. ERC 및 영역 재채움 DRC 오류·경고·제외, 미연결과 회로도 불일치 모두 0건이다. ERC 4종, DRC 5종의 기존 무시 설정을 유지했다. Fontconfig 및 독립 pcbnew 초기화 진단이 있었고 검사는 완료했다. [배선 길이와 기준면 검사](pcb.md) 및 DXF 비교를 통과했다. D06 케이스와 보드 렌더링은 이전 버전 자료다.

1. AN1139는 HDMI 응용 예다. 제조사 전체 데이터시트와 DP용 진리표를 확보해 핀맵, 두 선택선의 동시 구동, OE LOW, 무전원 HPD·AUX 정격과 누설을 확인한다. 응용 문서의 제어핀 10~100nF 권장과 달리 리셋 순서 유지를 위해 C15 1nF와 OE 풀다운을 유지했다. U1 세 전원 핀에 대한 C1/C2 두 개의 바이패스 효과와 격리 성능을 검토한다.
2. [ZH42 공통 패키지 도면 PD-2035](https://www.diodes.com/datasheet/download/PI3PCIE3442A.pdf#page=12)을 기준으로 [프로젝트 랜드](../../duo/Duo.pretty/ZH42.kicad_mod)를 작성했다. 피치 0.5mm, 패드 0.28×0.63mm, 열 간격 3.18/8.68mm, 중앙 접지 1.8×7mm다. 중앙 페이스트는 1.2×0.95mm 창 5개로 약 45%다. 중앙 홀 없이 주변 접지로 연결했으므로 열 경로, 납량, 방향과 실장 수율을 확인한다. D06의 BGA 스텐실 조건은 폐기한다. U3 열 홀, DP 두께·슬롯과 J6 후삽 조건은 유지한다.
3. 전원 기동·리플·부하 과도 응답과 인덕터 온도를 확인하고 키 복귀를 시험한다. 제조사 적층으로 임피던스와 차동 결합을 검토한다. 두 입력의 선택·분리, 무전원 역급전, 4K60, HBR3 및 ESD는 [실물 시험](validation.md) 전이다. 펌웨어와 제조 파일은 발행하지 않았다.

## U1 선택 및 무전원 정격 재검토

[전체 데이터시트가 공개된 U1 대체 후보와 재고](u1-alternatives.md)도 검토했다.

2026-12-26 · PI3WVR13412ZHEX · **두 선택 입력의 동시 구동 예와 OE 극성 확인. 포트별 진리표와 무전원 정격은 미확인.**

[Diodes 제품 페이지](https://www.diodes.com/part/view/PI3WVR13412)의 공개 [DS40500 Rev 5-2](https://www.diodes.com/databrief/download/PI3WVR13412-brief.pdf)와 [LCSC C2150846 자료](https://datasheet.lcsc.com/datasheet/pdf/4b2dfc6c10c9875e1e04285ae5007d27.pdf?productCode=C2150846)는 한 쪽짜리 요약서다. [DS40196](https://www.diodes.com/datasheet/download/PI3WVR12412.pdf)은 단종된 PI3WVR12412 문서로, 표지의 후속품 안내에 PI3WVR13412가 등장한다. 그 진리표와 전기 정격을 D07에 적용하지 않았다.

[AN1139 그림 1](https://www.diodes.com/assets/App-Note-Files/PI3WVR13412-DP1.4-HDMI2.0-Mux-Demux-Appnote-rev1.0.pdf#page=1)에서 2번 GPU_SEL과 5번 DDC/AUX_HPD_SEL은 같은 신호로 구동된다. [2.2.2절](https://www.diodes.com/assets/App-Note-Files/PI3WVR13412-DP1.4-HDMI2.0-Mux-Demux-Appnote-rev1.0.pdf#page=5)은 OE의 HIGH 활성화를 명시한다. KiCad 10.0.9로 다시 추출한 루트 넷리스트에서 U1.2와 U1.5는 SEL_RC, U1.25는 MUX_EN이다. 다음 표는 D07에서 만들 수 있는 정상 논리 조합과 확인 범위다.

| VDD | OE | 두 SEL | 확인 범위 |
|---|---|---|---|
| 정상 | LOW | LOW 또는 HIGH | 비활성 명령. 각 경로의 고임피던스 여부와 누설 한계 미확인 |
| 정상 | HIGH | LOW | 활성화. A/B 중 어느 쪽이 선택되는지 미확인 |
| 정상 | HIGH | HIGH | 활성화. 반대 레벨과 함께 ML·AUX·HPD 경로별 선택 확인 필요 |
| 0V | 무관 | 무관 | 정상 논리표 적용 불가. 허용 단자 전압, Ioff 및 VDD 역급전 미확인 |

DS40500의 VDD 3.3V ±10%는 동작 범위다. AN1139 2.1.3·2.1.5절과 6쪽의 DDC·HPD 4V 내성 설명에는 VDD=0V 조건이 없다. 고속 채널의 4.05GHz 오프 격리 수치도 DC 누설 한계가 아니다. J3.18에는 U2가 직렬로 있지만 J1.18과 J2.18은 U1.16과 U1.15에 각각 직결된다. 세 포트의 메인 링크와 AUX도 U1까지 이어진다. 보드 전원이 꺼지고 PC 또는 모니터가 켜진 조건에서 단자별 역급전 경로가 남으므로 정격 확인 전 실제 기기 연결을 보류한다.

### 제조사 요청 항목

[제품 페이지](https://www.diodes.com/part/view/PI3WVR13412)의 Get Datasheet 또는 Request Documents에서 아래 내용을 요청한다. 문의는 발송하지 않았다.

> Please provide the full PI3WVR13412ZHEX datasheet and the DP 2:1 truth table for OE, GPU_SEL and DDC/AUX_HPD_SEL, including which port is selected for each logic level and the state of ML, AUX and HPD when disabled. Can pins 2 and 5 be tied together for native DisplayPort? With VDD at 0 V or ramping and external DP devices powered, please specify allowed continuous voltages, maximum off-state leakage, injection current limits, back-power protection and sequencing requirements for the common and A/B ports and control pins.

## JLCPCB 재고

2026-12-26 10:28~10:29 KST 공개 상세 페이지에서 36종 모두 MPN과 재고 수량을 대조했다. 장당 106개 실장, J4와 TP1~TP9는 DNP다. 10장 기준 순수량을 충족한다. 재고 예약, 손실분, 주문 단계의 부품 매칭 및 공정 승인은 포함하지 않는다.

| JLCPCB | MPN | 10장 필요 | 공개 재고 |
|---|---|---:|---:|
| [C2761456](https://jlcpcb.com/partdetail/C2761456) | 3VD51203-3D6A-7H | 30 | 177 |
| [C1972949](https://jlcpcb.com/partdetail/C1972949) | TPD1E01B04DPLR | 240 | 8,373 |
| [C2886894](https://jlcpcb.com/partdetail/C2886894) | TL3342F260QG | 50 | 2,116 |
| [C434837](https://jlcpcb.com/partdetail/C434837) | VLS5045EX-6R8M | 10 | 1,616 |
| [C1972959](https://jlcpcb.com/partdetail/C1972959) | TPD2E2U06DRLR | 40 | 11,155 |
| [C2150846](https://jlcpcb.com/partdetail/C2150846) | PI3WVR13412ZHEX | 10 | 3,459 |
| [C719745](https://jlcpcb.com/partdetail/C719745) | AQY212GS | 10 | 3,522 |
| [C5215918](https://jlcpcb.com/partdetail/C5215918) | THVD1406DR | 10 | 4,115 |
| [C205990](https://jlcpcb.com/partdetail/C205990) | TPS22810DBVR | 10 | 7,176 |
| [C2071868](https://jlcpcb.com/partdetail/C2071868) | AP63200WU-7 | 10 | 8,218 |
| [C474893](https://jlcpcb.com/partdetail/C474893) | KF350-3.5-3P | 10 | 10,194 |
| [C284931](https://jlcpcb.com/partdetail/C284931) | LTST-C170KFKT | 10 | 16,016 |
| [C2934560](https://jlcpcb.com/partdetail/C2934560) | ESP32-C3-WROOM-02-N4 | 10 | 16,645 |
| [C22930](https://jlcpcb.com/partdetail/C22930) | 0603WAF1963T5E | 10 | 27,132 |
| [C48260](https://jlcpcb.com/partdetail/C48260) | TPD1E10B06DPYR | 70 | 228,636 |
| [C1636](https://jlcpcb.com/partdetail/C1636) | 0603CG102J500NT | 10 | 34,121 |
| [C19224](https://jlcpcb.com/partdetail/C19224) | PESD5V0S1BA,115 | 30 | 106,745 |
| [C98221](https://jlcpcb.com/partdetail/C98221) | LTST-C170KGKT | 20 | 78,737 |
| [C883129](https://jlcpcb.com/partdetail/C883129) | BSMD1206-100-6V | 10 | 61,438 |
| [C151296](https://jlcpcb.com/partdetail/C151296) | SMF5.0A | 10 | 72,433 |
| [C165948](https://jlcpcb.com/partdetail/C165948) | TYPE-C-31-M-12 | 10 | 193,264 |
| [C431540](https://jlcpcb.com/partdetail/C431540) | MSK12C02 | 10 | 215,067 |
| [C23221](https://jlcpcb.com/partdetail/C23221) | 0603WAF6202T5E | 10 | 259,266 |
| [C107086](https://jlcpcb.com/partdetail/C107086) | CC0603KRX7R9BB273 | 10 | 310,135 |
| [C12891](https://jlcpcb.com/partdetail/C12891) | CL31A226KAHNNNE | 30 | 1,763,819 |
| [C17909](https://jlcpcb.com/partdetail/C17909) | 1206W4F1200T5E | 10 | 690,702 |
| [C1635](https://jlcpcb.com/partdetail/C1635) | 0603CG101J500NT | 10 | 804,023 |
| [C22935](https://jlcpcb.com/partdetail/C22935) | 0603WAF1004T5E | 60 | 5,346,411 |
| [C22828](https://jlcpcb.com/partdetail/C22828) | 0603WAF1800T5E | 10 | 1,998,742 |
| [C1592](https://jlcpcb.com/partdetail/C1592) | CL10A105KO8NNNC | 20 | 5,857,995 |
| [C23345](https://jlcpcb.com/partdetail/C23345) | 0603WAF220JT5E | 20 | 5,897,894 |
| [C21190](https://jlcpcb.com/partdetail/C21190) | 0603WAF1001T5E | 70 | 31,256,431 |
| [C14663](https://jlcpcb.com/partdetail/C14663) | CC0603KRX7R9BB104 | 60 | 31,005,635 |
| [C23186](https://jlcpcb.com/partdetail/C23186) | 0603WAF5101T5E | 20 | 11,744,983 |
| [C25804](https://jlcpcb.com/partdetail/C25804) | 0603WAF1002T5E | 90 | 54,262,032 |
| [C15850](https://jlcpcb.com/partdetail/C15850) | CL21A106KAYNNNE | 10 | 9,490,988 |
