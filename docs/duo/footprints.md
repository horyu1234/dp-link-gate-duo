# Link Gate Duo · LGD-DP2 · REV D12 · 부품과 풋프린트 검토

2026-12-26 · [Duo 회로도](../../duo/link-gate-duo.kicad_sch) · [핀별 연결](wiring.md) · [선정표](bom.csv) · [실물 시험](validation.md)

[배치·배선 결과](pcb.md)와 함께 읽는다. 관측 패드 추가 후 136개 위치에 풋프린트를 지정했다. J6는 나사 단자대로 변경했다. 126개 실장 후보에 제조사·MPN·LCSC 번호를 입력했다. J4는 2.54mm 피치의 1.2mm 패드 4개, TP1~TP9는 지름 1mm 패드다. 모두 뒷면 구리와 마스크 개구만 사용하며 드릴과 페이스트가 없다. [2026-12-26 JLCPCB 재고 검토](jlcpcb-stock-d06.md)의 D06 부족 품번을 [D07에서 교체했다](revision-d07.md). 실장 가능 여부와 제조 수율은 확인 전이다.

## 프로젝트 라이브러리

[fp-lib-table](../../duo/fp-lib-table)은 프로젝트 기준 상대 경로를 사용한다. D40은 표준 랜드이며 나머지 표의 랜드는 Duo 전용이다. 다른 위치는 KiCad 10 표준 라이브러리로 검사했다.

| 대상 | 근거와 구현 | 배치 및 제조 조건 |
|---|---|---|
| R32~39 | [UNI-ROYAL 0201WMF1002TEE](https://jlcpcb.com/partdetail/C473048) 10kΩ ±1% · [전용 랜드](../../duo/Duo.pretty/R_0201_Bias.kicad_mod) | 비극성 0201, 1=신호, 2=VBIAS. 패드 0.30mm 정사각, 중심 간격 0.50mm. 프로젝트 선택값으로 조립사 스텐실 검토 필요 |
| C18~25 | [Murata GRM033R61A224KE90D](https://jlcpcb.com/partdetail/C76936) 220nF 10V · [전용 랜드](../../duo/Duo.pretty/C_0201_AC.kicad_mod) | 0201, R32~39와 같은 패드 치수. 1=J3 쪽, 2=U1 쪽. 쌍 간 중심 간격 0.60mm. 스텐실 검토 필요 |
| SW1~5 | [XKB 도면](https://datasheet.lcsc.com/datasheet/pdf/56c8799ae5193945a16a1ffbe378246a.pdf) · [전용 랜드](../../duo/Duo.pretty/TS-1187A-B-A-B.kicad_mod) | 패드 중심 ±3.0 / ±1.875mm, 크기 1.0×0.75mm. 위 A/B는 1, 아래 C/D는 2. 90° 회전 금지 |
| U2 | [AQY212GS](https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy212gs), [SOP4](../../duo/Duo.pretty/PhotoMOS_SOP4.kicad_mod). 1 LED+, 2 LED−, 3/4 접점 | 패드 1.2×0.8mm, 열 간격 6mm, 피치 2.54mm. 1번 마크, 실제 납품 도면과 튜브 실장 가능 여부 확인 |
| D9~32 | [TPD1E01B04DPLR](https://www.ti.com/lit/ds/symlink/tpd1e01b04.pdf), [DPL2](../../duo/Duo.pretty/DPL2.kicad_mod), 양방향 | 0201, 패드 0.25×0.30mm, 중심 간격 0.43mm는 프로젝트 선택이다. DPL 전용 랜드와 스텐실 승인 필요 |
| D33~39 | [TPD1E10B06DPYR](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf), [DPY2](../../duo/Duo.pretty/DPY2.kicad_mod), 양방향 | 패드 0.30×0.50mm, 중심 간격 0.70mm. DPL과 구분 |
| U6 | [TPS22810DBVR](https://www.ti.com/lit/ds/symlink/tps22810.pdf) DBV 1~6 VIN/GND/EN·UVLO/CT/QOD/VOUT | SOT-23-6, [C205990](https://www.lcsc.com/product-detail/C205990.html). CT는 GND 기준이며 이전 U6와 혼용 금지 |
| J6 | [KEFA KF350-3.5-3P 도면](https://datasheet.lcsc.com/datasheet/pdf/ccb82b2c509eee845ba86da34686681d.pdf) 기준 [프로젝트 랜드](../../duo/Duo.pretty/KF350_3P_Right.kicad_mod) | 3.5mm 피치, 핀 지름 0.8mm, 명목 드릴 1.05mm, 완성 홀 1.00~1.10mm, 패드 2mm. 사각 1번이 뒤쪽이다. 전선은 오른쪽에서 넣는다. THT 후삽 공정과 나사 접근을 확인한다. |
| J5 | [USB_C_HRO_Edge](../../duo/Duo.pretty/USB_C_HRO_Edge.kicad_mod) | KiCad HRO TYPE-C-31-M-12의 패드를 유지하고 외곽을 넘는 앞면 실크 선 3개를 제거했다. |
| J1~3 | [FOXCONN 도면 301-0000-3122](https://static.chipdip.ru/lib/765/DOC042765265.pdf) 기준 [DP_3VD51203](../../duo/Duo.pretty/DP_3VD51203.kicad_mod). 1번 x=+5.5mm, 20번 x=−4mm. 신호 0.28×2.35mm, 피치 0.5mm | 원점은 뒤쪽 실드 슬롯 두 개의 중점. 보드 끝은 로컬 y=+10.96mm. 완성 슬롯 0.60×2.20 및 0.60×1.70mm. 완성 두께 1.60±0.05mm를 제조사와 협의한다. 기존 1:1 커넥터의 원점과 슬롯 치수를 재사용하지 않는다. |
| U1 | [TI RET0040A](https://www.ti.com/lit/ds/symlink/tmuxhs4612.pdf#page=30) · KiCad 표준 랜드에서 만든 [RET0040A_GNDVias](../../duo/Duo.pretty/RET0040A_GNDVias.kicad_mod) | 0.4mm 피치, 0.45×0.20mm 랜드, EP 41은 1.70×4.50mm GND. 0.30mm 홀 6개와 페이스트 창 4개. 스텐실과 방향 승인 필요 |
| D40 | [JSCJ 1N4148WS](https://jlcpcb.com/partdetail/C2128) · D_SOD-323 | 1=K, 2=A |
| U3 | [Espressif v1.7 그림 11-1](https://documentation.espressif.com/esp32-c3-wroom-02_datasheet_en.pdf)의 [모듈 랜드](../../duo/Duo.pretty/ESP32-C3-WROOM-02.kicad_mod). 측면 피치 1.5mm, 중앙 GND 19번 2.9mm 정사각형, 0.58mm 마스크·페이스트 창 9개 | 표준 랜드의 열 홀 0.20mm 12개가 기본 드릴 규칙과 충돌했다. D04은 0.30mm 홀과 0.60mm 구리 패드를 선택했다. **드릴값은 프로젝트 선택**이다. 홀 가장자리와 마스크 창의 명목 여유를 0.11mm로 늘렸다. 제조사에 텐팅·충전 및 정렬 공차를 확인한다. 안테나 아래 전층 금지 영역을 두었으며 케이스와 보드 가장자리의 RF 이격은 배치 시 별도 확인한다. |
| D2~5 | [TI DRL0005A, 4220753/E](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf)의 [랜드 예](../../duo/Duo.pretty/DRL0005A.kicad_mod). 패드 0.67×0.30mm, 열 간격 1.48mm, 피치 0.5mm | 표준 SOT-553의 간격 0.15mm로 8건이 검출됐다. 제조사 권장 폭을 적용해 간격 0.20mm를 확보했다. 일반 간격 규칙을 변경하지 않았다. |
| L1 | [TDK VLS5045EX-6R8M](https://product.tdk.com/en/search/inductor/inductor/smd/info?part_no=VLS5045EX-6R8M)의 [6.8µH 랜드](../../duo/Duo.pretty/VLS5045EX.kicad_mod). 패드 1.5×4mm, 안쪽 간격 2.1mm | 포화 전류·온도 상승과 주변 구리, SW 루프 면적을 확인한다. |

[U1 C44538837](https://jlcpcb.com/partdetail/C44538837), [U3 C2934560](https://www.lcsc.com/product-detail/C2934560.html), [USB 직렬저항 C23345](https://www.lcsc.com/product-detail/C23345.html), [LED3 C284931](https://www.lcsc.com/product-detail/C284931.html)은 Duo 신규 선정이다. D05~D12 신규 부품과 RS-485를 제외한 공용 부품은 [1:1 선정표](../parts/lcsc-selection.csv)의 동일 부품을 참조했다. LED3의 후보 LTST-C170KFKT는 주황색이다. 회로도 표시도 ORANGE로 맞췄다.

## 검사 재현

저장소 루트에서 Python 3과 KiCad CLI 10.0.9를 사용했다. 아래 검사는 새 XML 넷리스트를 임시 경로에 추출하고, 핀별 예상 넷·개별 NC·부품 필드·DNP·ERC를 확인한다. 두 번째 명령은 회로도 필드 변경 시에만 BOM을 갱신한다.

```sh
python3 scripts/verify_duo.py
kicad-cli sch export bom --fields 'Reference,Value,Manufacturer,MPN,LCSC Part,Footprint,QUANTITY,DNP' --labels 'Reference,Value,Manufacturer,MPN,LCSC Part,Footprint,Qty,DNP' -o docs/duo/bom.csv duo/link-gate-duo.kicad_sch
```

[검증 스크립트](../../scripts/verify_duo.py)는 D12 연결에 맞춰 작성했다. 핀과 넷을 의도적으로 변경할 때는 검토 후 기대값도 갱신한다. ERC의 기본 무시 항목은 [배선표](wiring.md)에 기록했다.

### D03 초기 임시 보드 검사

KiCad Python으로 55개 위치를 35mm 간격으로 놓고, XML의 핀·넷·부품 필드를 적용한 4층 검사판을 임시 경로에 만들었다. 각 위치의 번호가 있는 패드 집합과 회로도 핀 집합을 대조했다. KiCad CLI의 `pcb drc --refill-zones --schematic-parity --severity-all` 결과는 형상 오류 0, 경고 0, 회로도 차이 0, **미연결 195건**이었다. 이 판은 트랙과 전원면이 없는 라이브러리 검사용이며 저장소에 포함하지 않는다.

이후 [실제 PCB 검사](pcb.md)에서 미연결은 0건이다. 임피던스와 제품 시험은 미실행이다. 이 검사로 커넥터 방향, WQFN 팬아웃, USB 전류, 무전원 격리, ESD 및 HBR3를 승인할 수 없다.

## D04 종단 부품

- [SHOU HAN MSK12C02 도면](https://datasheet.lcsc.com/datasheet/pdf/5162155576bfd231c35aa9a893d25c8c.pdf)과 KiCad 표준 SW_SPDT_Shouhan_MSK12C02를 대조했다. 로컬 X 위치 −2.25, +0.75, +2.25mm가 각각 1, 2, 3번이다. 돌기 홀 2개는 지름 0.85mm, 간격 3mm다. SH 탭 4개는 GND다. 접점 정격 12V DC 50mA다.
- [R19 1206W4F1200T5E](https://www.lcsc.com/product-detail/C17909.html)는 120Ω ±1%, 250mW다. 3.3V 차동을 지속 인가한다고 가정하면 최소 저항 118.8Ω에서 27.8mA, 91.7mW다. 외부 드라이버의 최대 차동전압과 온도 디레이팅은 별도 검토한다.

## 제작 전 확인 사항

1. 세 포트 각각 CONFIG 13/14의 독립 1MΩ, RETURN 19의 GND 연속성 및 DP20 절연을 실측한다. [규격 적용 범위](revision-d06.md)를 확인한다.
2. U6 이후 22µF 입력과 부하에 대한 돌입전류를 검토한다. USB 데이터와 전원을 함께 사용할 때 열거 전 및 suspend 전류 조건을 확인한다. J4에 두 번째 전원을 공급하지 않는다.
3. 무전원과 MUX_EN LOW를 구분해 각 입력에 대해 AUX 공통 모드·HPD·누설을 측정한다. 두 PC와 모니터를 각자 켜고 끄면서 부분 기동과 순간 연결을 확인한다.
4. 메인 링크의 D9~32를 채널 손실 예산과 함께 결정한다. 제조사와 완성 두께, WQFN 탈출 규칙, 마스크, 열 홀, 임피던스 스택업을 확정하기 전 제조를 승인하지 않는다. D12 제조 출력은 [견적과 CAM 검토용](order-d12.md)이다.
