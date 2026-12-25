# v1.1-dev 회로·PCBA 준비 기록

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](README.md)

2026-09-19. 사용자 요청 범위는 회로 직접 수정, LCSC 재고 우선 선정, JLCPCB PCB 제작+실장 준비다. 목표 링크는 DP 1.4 HBR3 8.1Gbps/lane다. **현재는 수정 설계이며 발주 승인본이 아니다.** 실물 보드·펌웨어·HBR3 링크·시스템 ESD 시험은 실행하지 않았다.

> **최신 수정: [2026-09-20 F10·Top 포트·벅 전원](#f10-top-buck).** 이전 절은 각각 당시 53개/51개 부품 설계의 이력입니다. 현재 54개 부품과 검사 결과·미완료 항목은 마지막 절을 따릅니다.

## 변경 사항과 근거

| 대상 | 반영한 변경 | 근거 |
|---|---|---|
| U1 | TSSOP → Texas_UQFN-10_1.5x2mm_P0.5mm | [TI TS3USB221A](https://www.ti.com/lit/ds/symlink/ts3usb221a.pdf), RSE0010A. **피치 0.5mm**이며 이전 검수의 0.4mm는 오기 |
| U3 | 실제 ESP-12F 랜드 위치에 맞춰 KiCad 22핀 번호로 정정 | 기존 EasyEDA 측면 9~16 → 15~22, 하단 17~22 → 9~14. GND15/RXD21/TXD22 대조 |
| U4 | 5V CH340X → **3.3V CH340C**, SOP16 | [WCH 데이터시트](https://www.wch-ic.com/downloads/CH340DS1_PDF.html). VCC(16)/V3(4)=3.3V, TXD2/RXD3, DTR13/RTS14 |
| Q1/Q2 | BEC 핀맵과 교차 결합 다운로드 회로, C11 EN-GND 1uF 추가 | [JSCJ C8512](https://www.lcsc.com/product-detail/C8512.html)의 1=B/2=E/3=C, [Espressif 자동 리셋](https://docs.espressif.com/projects/esptool/en/latest/esp8266/advanced-topics/boot-mode-selection.html) |
| D1 | USBLC6 내부 단락 위험 제거, TPD2E2U06DRLR로 교체 | [TI TPD2E2U06](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf): 3/5 독립 IO, 4 GND, 1/2 NC, 1.5pF typ. 분배기의 양방향 표기보다 제조사 단방향 내부 회로를 기준으로 함 |
| U2/R17 | power-off isolation을 가진 TS5A3160 유지, NC-GND에 1k 추가 | [TI TS5A3160](https://www.ti.com/lit/ds/symlink/ts5a3160.pdf)의 make-before-break 중첩 7ns typ/15ns max. R17이 순간 GND 전류를 약 3.3mA 수준으로 제한; HPD LOW·파형은 시험 필요 |
| J3 | GCT 지정 패턴 → HRO TYPE-C-31-M-12 실제 패턴 | C165948, 기존 홀 간격 DRC 오류 제거 |
| D2/D3 | Nexperia PESD5V0S1BA,115 / Littelfuse SMF5.0A로 MPN 확정 | [Nexperia](https://assets.nexperia.com/documents/data-sheet/PESD5V0S1BA.pdf), [Littelfuse 공급 페이지/데이터시트](https://www.lcsc.com/product-detail/C151296.html). D3 단방향 기호와 SOD123F 패턴 적용 |
| 전체 | 53개 부품 MPN·LCSC 지정, 프로젝트 라이브러리와 3D 모델 포함 | [선정부품 CSV](parts/lcsc-selection.csv). UART/AUX/HPD 계층 방향과 미지정 핀 유형도 정정 |

기본 리셋 논리의 정적 해석은 다음과 같다. DTR/RTS는 API의 asserted 값이 아니라 **물리 전압**이다. 전환 중 C11 충·방전과 드라이버 동작은 표로 검증되지 않는다.

| DTR | RTS | GPIO0 | EN |
|---|---|---|---|
| LOW | LOW | 풀업 HIGH | 풀업 HIGH |
| LOW | HIGH | Q1이 LOW로 당김 | 풀업 HIGH |
| HIGH | LOW | 풀업 HIGH | Q2가 LOW로 당김 |
| HIGH | HIGH | 풀업 HIGH | 풀업 HIGH |

## 2026-09-19 검증

- KiCad CLI 10.0.6으로 전체 계층 넷리스트 재추출: 53개 부품, 연결 넷 48개, NC 넷 32개.
- ERC: **오류 0, 경고 0**. 핀 타입·그리드를 수정했으며 검사 심각도를 낮추지 않았다.
- PCB: 부품·패드·넷 동기화, 제어/전원/AUX 재배선, GND 리턴/스티칭 및 zone refill 수행. 최종 DRC 수치는 이 문서의 아래 실행 결과를 따른다.
- J1/J2 메인 링크 8개 신호의 기존 선분·via 형상을 유지했다. 길이·스큐의 기하학 비교는 HBR3 신호 무결성 시험이 아니다.
- D1 DRL 표준 랜드의 0.15mm 패드 간격에만 0.15mm 로컬 규칙을 적용했다. [JLCPCB SMD pad-to-pad 최소 0.15mm](https://jlcpcb.com/capabilities/pcb-capabilities)와 일치하며 트랙 간격과 일반 net class는 유지했다.
- 기존 DRC 무시 검사 5개: missing_courtyard, track_not_centered_on_via, tuning_profile_track_geometries, footprint_filters_mismatch, footprint_type_mismatch. 이번에 새 제외/무시 항목을 추가하지 않았다. ERC에도 기존 무시 검사 4개(single_global_label, four_way_junction, simulation_model_issue, footprint_filter)가 있으며 그대로 유지했다. ERC/DRC 제외 목록은 모두 비어 있다. 특히 courtyard 검사가 충분하지 않아 실제 부품 외형/높이/조립 간격의 제조 검토가 필요하다.
- KiCad Python 네이티브 변경 API가 macOS에서 충돌하여 해당 편집 경로를 중단했다. 이후 파일 편집과 KiCad CLI로 저장·재검증했다. 충돌 전후 원본을 비교했고 과거 제조 파일은 보존했다.

## 재고와 JLCPCB 실장

[CSV](parts/lcsc-selection.csv)의 재고는 2026-09-19에 조회한 공개 페이지 표시값이며, 검색 인덱스의 수집 시점이 더 오래된 항목은 Notes에 표시했다. 재고 확보나 계정 내 예약을 의미하지 않는다. 직접 LCSC 페이지 요청이 403으로 거부되어 공개 검색 페이지를 사용한 항목이 있다. 발주 시 BOM 매칭 화면에서 다시 확인한다.

JLCPCB에 [DP 커넥터 C2761456](https://jlcpcb.com/partdetail/Foxconn-3VD51203_3D6A7H/C2761456), [ESP-12F C82891](https://jlcpcb.com/partdetail/AiThinker-ESP_12F_ESP8266MOD/C82891), [스위치 C2886898](https://jlcpcb.com/partdetail/ESwitch-TL3342F160QG/C2886898), [D1 C1972959](https://jlcpcb.com/partdetail/TexasInstruments-TPD2E2U06DRLR/C1972959) 등의 SMT 지원 페이지가 있다. **[K1/K2 TQ2SA-5V C2858038](https://jlcpcb.com/partdetail/PANASONIC-TQ2SA5V/C2858038)도 JLCPCB의 Extended 실장 지원 목록에서 확인했다.** 공개 페이지에는 주문 가능한 수량이 노출되지 않아, LCSC 재고 1,957개 표시와 별개로 JLCPCB 견적에서 현재 수량 및 선구매 필요 여부를 확인해야 한다. 주문 수량에 따른 손실 수량, 양면 실장, 커넥터 실드의 스루홀 납땜 공정도 견적 대상이다.

## 2026-09-19 당시 남은 조건

1. **HBR3 채널 검증:** 기존 JLC04161H-7628 기록과 W/S=0.1552/0.13mm를 유지했지만 제조사 승인 스택업/임피던스 계산서·쿠폰/TDR 결과가 없다. 커넥터 C2761456의 8.1Gbps 정격도 확보하지 못했다. 보드가 케이블 2개와 접속부를 추가하므로 전체 채널 손실·반사·스큐·via 불연속 검토 및 실제 HBR3 링크 시험이 필요하다. AUX 재배선의 100Ω·쌍간 길이 조절도 완료 판정하지 않았다.
2. **전원:** AP2112 600mA는 전류 정격이며 발열 검증이 아니다. 입력 5V, 부하 300mA에서 LDO 손실은 약 0.51W, 500mA에서는 0.85W다. 릴레이만 약 56mA/5V를 사용한다. WiFi 송신 펄스, CH340C 3.3V 부하, LED, PTC 온도 디레이팅을 포함한 최대/평균 전류와 온도 측정이 필요하다. CC는 수동 Rd뿐이며 전류 광고를 읽거나 USB 구성 전 전류를 제한하는 회로가 없다. 모든 USB 호스트에서 전원 규격을 충족한다고 승인하지 않는다.
3. **기능:** USB 인가/제거와 릴레이 접점 바운스, 무전원 AUX·HPD와 역급전, 기본 HPD LOW, esptool 다운로드(드라이버별 DTR/RTS), GPIO0/2/15 스트랩, RST NC의 안정성, LED2의 낮은 전압 여유를 확인한다. U1/U2 power-off isolation 사양은 릴레이 전환 중 동작 보장이 아니다.
4. **보호·기구:** 부품 TVS 정격은 시스템 ESD 합격 근거가 아니다. 메인 링크와 USB D± 외장 TVS는 없다. DP19 RETURN 분리 유지의 적합성, 부품 실장 방향/페이스트, 안테나 돌출 및 케이스 간섭, DP 커넥터 강도와 열 프로파일을 검토한다.

이번에는 주문용 거버/CPL 승인본을 발행하거나 발주하지 않았다. `production/20260604/`는 변경 전 설계 산출물이다. 현재 CSV는 부품 선정표이며 최종 구매/실장 승인 BOM이 아니다.

## 2026-09-19 정적 검사 결과

2026-09-19, ERC 20:29 KST / DRC 20:34 KST, KiCad CLI 10.0.6. `--severity-all --exit-code-violations`로 실행하고 종료 코드와 JSON 보고서를 함께 확인했다.

| 검사 | 오류 | 경고 | 미연결 | 회로도와 PCB 불일치 |
|---|---:|---:|---:|---:|
| 전체 계층 ERC | 0 | 0 | — | — |
| zone refill 후 PCB DRC | 0 | 0 | 0 | 0 |

53개 부품의 회로도·PCB·선정 CSV에서 제조사/MPN/LCSC 번호와 풋프린트가 일치한다. 회로도 넷과 모든 번호 있는 PCB 패드의 넷도 대조했다. DP20 두 NC 분리, DP19 RETURN 분리, U1/D1 AUX 극성, CH340C 전원/핀, Q1/Q2 B/E/C, ESP UART와 전원, R17 HPD 클램프, C11 EN 연결을 별도로 확인했다. 검사가 잘못된 핀 교환을 잡는지 확인하기 위해 메모리 내 사본에서 Q1 E/C, D1 AUX P/N, U3 GND/RXD를 각각 교환했고 세 경우 모두 실패했다. 원본 파일에는 변이를 적용하지 않았다.

기준 커밋 `3668ba85380f764b18a358417ed1cb2b7aaa5a62`의 수정 전 PCB와 메인 링크의 **선분 64개와 via 8개** 좌표·폭·층·크기·드릴·넷을 비교해 일치를 확인했다. via 한 개를 뺀 사본은 비교에 실패했다. 저장 스택업도 원본과 같다.

| 차동쌍 | P 선분 길이 (mm) | N 선분 길이 (mm) | P/N 차이 (mm) | 신호 via |
|---|---:|---:|---:|---|
| ML0~ML3 각각 | 22.216535 | 22.204109 | 0.012426 | P/N 각 1개 |

위 값은 선분 중심선의 기하학적 길이 합이며 via 수직 길이, 커넥터 내부 길이, 전파 지연을 포함하지 않는다. 형상 보존과 작은 길이차는 HBR3 채널 시험을 대체하지 않는다. 회로도 PDF와 상면 3D 렌더도 확인했으며, 3D 모델이 없는 부품과 제조사 courtyard 확인은 기구 검토에 남긴다.

재현 명령(보고서는 임시 폴더):

```bash
kicad_cli=/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli
review_dir=$(mktemp -d /tmp/dp-link-review.XXXXXX)
"$kicad_cli" sch export netlist --format kicadxml -o "$review_dir/netlist.xml" dp-link-gate-hw.kicad_sch
"$kicad_cli" sch erc --format json --severity-all --exit-code-violations -o "$review_dir/erc.json" dp-link-gate-hw.kicad_sch
"$kicad_cli" pcb drc --refill-zones --schematic-parity --all-track-errors --format json --severity-all --exit-code-violations -o "$review_dir/drc.json" dp-link-gate-hw.kicad_pcb
```

실행 환경에는 기존 Fontconfig 캐시 버전 경고가 출력됐다. ERC/DRC 위반은 아니며 회로도 PDF와 PCB 렌더 출력은 성공했다. KiCad GUI가 열려 있다면 디스크의 수정본을 다시 읽은 뒤 검토한다.

회로 수정·GUI 로드 복구 당시 검증한 원본 SHA-256 (후속 외관 수정본은 아래 별도 기록):

| 파일 | SHA-256 |
|---|---|
| `dp-link-gate-hw.kicad_pcb` | `f999bd391883755dbfd559591501d961904f12fe26e58ca61ec6e18e01a1ea7d` |
| `dp-link-gate-hw.kicad_sch` | `06deb2197c373f68b3a60f3cb2d565b7c84fd631f92ea4db48c6995e20ef29e5` |
| `sheets/aux_hpd_switch.kicad_sch` | `26f0aa57428138b5b676b86ff8e874698ae4cb0faf6a9615fe2f772da35bd44d` |
| `sheets/buttons.kicad_sch` | `f4129a35050950ec20387667b98e941bd36e199e5280b824eb042da91154dd43` |
| `sheets/dp_passthrough.kicad_sch` | `a13544c5fb88e0a8407e8cd669d57e21472f80519d8b13b62499b64203ae53c2` |
| `sheets/mcu.kicad_sch` | `496a631f3ede4af695607b86b6dbc1deab5c7c03e509064876fe3ef19dece3d4` |
| `sheets/power.kicad_sch` | `519bb1b8958f0666d606d84291dc1fde16d9c1cdf2b593a590698b6cd1bcc30d` |
| `dp-link-gate-hw.kicad_pro` | `1d34d4e79a06e595256c8bdf157fc7a1cf0637da61290d2f5524ef5ba8042d20` |
| `dp-link-gate-hw.kicad_dru` | `38c765098fb773c1d3a30bb056e3b527434f38705d7cf7fefc50bfc318a06e2b` |


## 2026-09-19 회로도 자동 복구 알림 수정

GUI에서 회로도를 열 때 자동 복구 안내가 나타나는 문제를 후속 수정했다. 루트의 하위 시트 5개에 `instances/project/path/page`가 누락되어 있었다. 누락은 기준 커밋에도 있었지만 앞선 CLI/ERC 검증에서는 GUI 로드 경고를 확인하지 못했다. [KiCad 10.0 로더](https://github.com/KiCad/kicad-source-mirror/blob/10.0/eeschema/files-io.cpp)의 페이지 번호 복구 알림 경로와 실제 저장 전후 차이를 대조했다.

추가한 C11/R17에도 인스턴스 경로의 시트 UUID 앞에 불필요한 `a`가 있었다. 각각 루트의 MCU/AUX_HPD_Switch 시트 UUID와 일치하도록 KiCad의 정상 저장으로 정정했다. KiCad 저장 시 사용자 정의 필드의 숨김 표기가 정규화되고, HPD_CLAMP의 직선 두 선분과 불필요한 접점이 정리됐다. 프로젝트의 표시용 회로 리비전도 v1.1-dev로 맞춰졌다. 검사 규칙은 변경하지 않았다.

- 원본을 임시 디렉터리에 백업한 뒤 KiCad GUI에서 저장하고 편집기를 닫았다.
- 수정본을 실제 Schematic Editor에서 다시 열어 **자동 복구 경고 없음**, 미저장 별표 없음, 전체 6개 시트 표시를 확인했다.
- 6개 페이지 번호가 고유하며 모든 배치 심볼의 프로젝트/계층 인스턴스 경로가 해당 시트와 일치함을 검사했다.
- 저장 전후 전체 넷리스트의 모든 핀 연결, 53개 부품의 값·품번·풋프린트·UUID가 동일하다. PCB 파일 SHA-256도 변경되지 않았다.
- 후속 ERC **오류 0 / 경고 0**, zone refill을 포함한 DRC **오류 0 / 경고 0 / 미연결 0 / schematic parity 0**. 기존 무시 검사 목록은 유지했다.

앞의 SHA-256 표는 이 정상 저장 시점의 파일 기준으로 갱신했다. 향후 회로도를 파일로 직접 편집했을 때는 CLI 검사에 더해 GUI의 열기→저장→재열기까지 확인한다. CLI가 읽었다는 사실만으로 GUI 자동 복구가 없다고 판단하지 않는다.

## 외관 정리 — 검정 마스크·흰색 실크

2026-09-19, 기준 커밋 `58b2483`. 양면 마스크를 Black, 실크를 White로 지정했다. 앞면 중앙의 긴 문구는 제품명·기능 설명·리비전으로 나누고 작은 링크 기호를 추가했다. 제작자·케이스 문구와 기존 서명은 뒷면으로 모았다. GPU/IN, MONITOR, USB/POWER, PWR 및 BOOT/RESET/USER 표기를 배치했다. RESET은 SW2의 기존 EN 제어를 가리키는 사용자 표시다.

부품 번호는 높이 0.8mm·선폭 0.15mm·수평 방향으로 통일하고 일부 위치를 조정했다. 주요 조작 표시는 1.05~1.2mm, 앞면 제품명은 1.8mm다. [JLCPCB 실크 인쇄 기준](https://jlcpcb.com/blog/pcb-silkscreen-printing-guide)의 최소 글자 높이 0.8mm·선폭 0.15mm를 반영했다.

- 원본과 수정본을 S-expression으로 대조했다. 허용한 차이는 실크 그래픽·Reference 표시 속성·마스크/실크 색상뿐이다. 57개 풋프린트의 위치·방향·패드, 전체 트랙·via·zone·넷, 외곽, 물리 스택업은 동일하다.
- 회로도·검사 설정은 변경하지 않았다. ERC는 이전 검증 결과를 유지하며 이번 외관 작업에서 재실행하지 않았다.
- 최종 PCB를 KiCad CLI 10.0.6으로 읽어 zone refill, all-track-errors, schematic parity, severity-all DRC를 실행했다. `2026-09-19T21:50:31` 로컬 보고서: **오류 0 / 경고 0 / 미연결 0 / 회로도 불일치 0**. 검사 심각도·제외·기존 무시 항목을 변경하지 않았다.
- 양면 3D 렌더를 확인했다. 일부 기존 부품 모델이 생략되거나 단순하게 보이며, 렌더의 색감·광택은 실물 마감과 다를 수 있다.

당시 실제 발주에도 [JLCPCB 색상 옵션](https://jlcpcb.com/quote/pcbOrderFaq/PCB%20Color) **Black / White**를 지정할 계획이었다. 2026-09-20 사용자가 지정한 이번 10장 시제품은 **Green / White**로 바뀌었으며 [README 발주 사양](../README.md#planned-jlcpcb-prototype-order--2026-09-20)을 따른다. 제조 산출물·발주는 진행하지 않았으며 앞의 HBR3·전원·실물 검증 조건은 그대로 남는다. 검증 보고서와 렌더는 임시 디렉터리 `/tmp/dp-link-appearance-20260919/`에 생성했다.

외관 수정본 `dp-link-gate-hw.kicad_pcb` SHA-256: `164991c22616bd0935cc48298a0a87384061df7afaca941d912695f0f3eb8f22`.


<a id="open-hpd-fix"></a>

## 2026-09-20 HPD 개방·제작 수정

기준 커밋 `9eda85e`. 사용자가 지정한 별도 전원과 HPD 개방 동작을 반영하고, 후속 검토 F7/F8 및 릴레이 랜드를 수정했다. 회로도·PCB·부품표·배선 문서를 함께 갱신했다. 아래 수치가 현재 파일의 정적 검사 결과이며, 위 2026-09-19 기록은 변경 전 이력이다.

### 반영한 회로와 PCB

| 대상 | 현재 수정 내용 |
|---|---|
| 메인 링크 F7 | 두 DP 케이블 사이 암–암 어댑터에 맞춰 J1→J2 `1→12, 3→10, 4→9, 6→7, 7→6, 9→4, 10→3, 12→1`. 회로도와 PCB 모두 교차 연결 |
| HPD 차단 | U2.3(NC)를 미연결로 두고 R17 1k 및 R3 100k 신호 풀다운 제거. GPIO4 LOW에서 GPU HPD 경로가 개방되고 HIGH에서 모니터 HPD 연결 |
| U2 전압 F8 | U2.5와 C5.1을 +5V_USB로 이동. 3.6V HPD 입력이 3.3V 스위치 전원 상한을 넘던 문제 수정 |
| 외부 전원 F9 | J3에 별도 정전압 **5V DC / 1A 이상** 공급. 앞면 `5V DC / 1A MIN`, 뒷면 `EXTERNAL SUPPLY: 5V DC / 1A MIN` 표시. F1은 BSMD1206-100-6V(C883129), 1A hold / 1.8A trip PTC |
| 릴레이 | `DPLinkGate:TQ2SA_Panasonic`: SA 권장 패드 1.0×2.94mm, 행 중심 9.56mm, 열 피치 2.54mm. PCB와 라이브러리의 잘못된 through-hole 속성을 SMD로 정정 |
| 배치·배선 | K1=(133.5,111.5), D4=(142,111.5)로 이동. 메인 링크 교차 배선, 보조·전원 배선과 접지 스티칭을 재구성. 패드 안에 있던 비아 홀을 패드 밖으로 옮김 |

메인 링크 매핑은 [Black Box 암–암 DisplayPort 커플러의 제조사 결선](https://www.blackbox.com/en-us/store/product/detail/video-coupler-displayport-female-to-displayport-female/va-dp-cpl)에 대조했다. 릴레이 핀 기능과 랜드는 [Panasonic TQ 데이터시트의 SA 형상·권장 패턴](https://industry.panasonic.com/ac/cdn/e/control/relay/signal/catalog/mech_eng_tq.pdf)을 따랐다. F1의 [JLCPCB 부품 목록](https://jlcpcb.com/partdetail/BHFUSE-BSMD1206_1006V/C883129)과 제품군 정격을 확인했고 선정표에 출처를 반영했다.

[TS5A3160 데이터시트](https://www.ti.com/lit/ds/symlink/ts5a3160.pdf)의 4.5~5.5V 조건에서 아날로그 신호 범위는 0~V+, 제어 입력 VIH 최소는 2.4V다. 따라서 5V로 공급해도 3.3V ESP 제어를 유지할 수 있다. 실제 전원 강하·과도 파형은 별도 측정 대상이다. GPIO4의 R5 10k는 **스위치 제어 입력**의 부팅 상태를 LOW로 정할 뿐 HPD 신호를 접지로 당기지 않는다. D2의 HPD_MON 보호 경로는 남아 있다.

사용자는 브레이크아웃 보드에서 HPD를 개방했을 때 연결 해제를 인식했다고 보고했다. 이번 개방 동작은 그 사용 조건과 요청을 반영한 설계 선택이다. 해당 경험은 이 PCB에서의 실측이나 모든 GPU의 인식 보장이 아니다. 이 보드가 꺼졌을 때는 기존처럼 K2 NC 접점으로 HPD가 우회 연결된다. 전원이 공급된 상태에서 GPIO4 LOW일 때 개방한다.

1A는 전원의 공급 가능 전류 하한이며 입력 전압은 5V다. PC USB 포트의 suspend 전류 적합성을 상시 운용 조건으로 요구하지 않는다. F1 변경과 외부 전원 표기는 LDO 발열·WiFi 피크 시험 결과를 뜻하지 않는다.

### 현재 정적 검사 결과

KiCad CLI 10.0.6, ERC `2026-09-20 00:11:58 KST`, DRC `2026-09-20 00:14:43 KST`. 종료 코드와 JSON 보고서를 모두 확인했다.

| 검사 | 오류 | 경고 | 미연결 | 회로도와 PCB 불일치 |
|---|---:|---:|---:|---:|
| 전체 계층 ERC | 0 | 0 | — | — |
| zone refill·저장 후 PCB DRC | 0 | 0 | 0 | 0 |

- 루트 넷리스트: **51개 부품, 연결 넷 47개, NC 넷 33개**. 모든 번호 있는 PCB 패드의 넷, 회로도·PCB·CSV의 제조사/MPN/LCSC 및 풋프린트가 일치한다.
- HPD 신호 넷에 R3/R17이 없고 U2.3이 독립 NC, U2/C5가 5V, R5는 제어 핀 풀다운임을 확인했다. DP20 두 핀의 개별 NC와 DP19 RETURN 분리도 유지했다.
- 메모리 사본에서 Q1 E/C, D1 AUX P/N, U3 GND/RXD, J2 메인 링크 1/12를 교환했을 때 연결 검사가 각각 실패했다. 원본에 변이를 적용하지 않았다.
- K1/K2의 실제 PCB 패드 치수·위치·번호가 프로젝트 라이브러리와 일치한다. SMD 전용 위치 CSV를 임시 출력해 **51개 전부 포함**, K1/K2 누락 없음과 마운팅 홀 제외를 확인했다. 조립 업체의 회전 기준 승인을 대신하지 않는다.
- 전체 비아 홀과 SMD 패드의 겹침을 별도 기하 검사했다. 홀 반경에 0.025mm 여유를 둔 검사에서 겹침 0건이다. 비아의 솔더마스크 처리는 발주 DFM에서 확인한다.
- C4/R4의 GND 패드는 실접속과 비아 귀환을 확보하고 solid zone 연결로 설정했다. 전역 thermal spoke 수나 clearance, ERC/DRC 심각도는 변경하지 않았다. `.kicad_pro`와 `.kicad_dru`는 기준 커밋과 동일하다. 기존 ERC 무시 4개와 DRC 무시 5개 및 빈 제외 목록을 유지했다.
- 파일 편집 후 회로도를 GUI에서 열기→저장→닫기→재열기하여 자동 복구 알림 없음과 6개 시트를 확인했다. 최종 회로도 PDF의 변경 시트와 양면 PCB 렌더를 확인했다. 일부 3D 모델은 생략되거나 단순화되어 있다.

### 메인 링크 형상 측정

기존 4층 스택업, W/S=0.1552/0.13mm를 유지하고 교차 경로를 새로 배선했다. 각 신호는 F↔B 비아 1개, 인접 GND 리턴 비아를 사용한다. 다음은 트랙 중심선 길이 합이며 수직 비아·커넥터 내부 길이는 포함하지 않는다.

| 차동쌍 | P 길이 (mm) | N 길이 (mm) | P/N 차이 (mm) |
|---|---:|---:|---:|
| ML0 | 33.979952 | 33.979952 | <0.000001 |
| ML1 | 37.979952 | 37.979952 | <0.000001 |
| ML2 | 41.979952 | 41.979952 | <0.000001 |
| ML3 | 45.979952 | 45.979952 | <0.000001 |

이 기하 측정은 100Ω이나 HBR3 동작을 입증하지 않는다. 제조사 스택업·임피던스 승인, AUX 차동 임피던스·스큐, 실제 GPU/모니터/두 케이블 채널에서 HBR3·HPD 개방 인식·무전원 전환, 전원·열·ESD·기구 시험은 남아 있다. [제작 전 확인](05-pcb-drc-checklist.md)을 따라 시제품 실측과 최종 DFM을 진행한다.

검증 보고서와 시험용 위치 CSV, PDF, 렌더는 `/tmp/dp-link-fix-20260919/`에 생성했다. 새 주문용 거버·승인 BOM/CPL은 발행하지 않았으며 `production/20260604/`는 변경 전 자료로 보존했다. 커밋·푸시·발주는 진행하지 않았다.

검증한 원본 SHA-256:

| 파일 | SHA-256 |
|---|---|
| `dp-link-gate-hw.kicad_pcb` | `c18a7f367bf55b4a29ee6a3ef3b5a586f8f6e339b30c44fbb51f497b4f8bdba8` |
| `dp-link-gate-hw.kicad_sch` | `06deb2197c373f68b3a60f3cb2d565b7c84fd631f92ea4db48c6995e20ef29e5` |
| `sheets/aux_hpd_switch.kicad_sch` | `3b1a5ca0a07192ee1a5d012016fc30ee55ca14b7d20e6abdc8a3d8f6bfd18405` |
| `sheets/buttons.kicad_sch` | `f4129a35050950ec20387667b98e941bd36e199e5280b824eb042da91154dd43` |
| `sheets/dp_passthrough.kicad_sch` | `a45228d68b9fa4eaea179c85075621e15d056b2af142e02e2620c70c070bf811` |
| `sheets/mcu.kicad_sch` | `496a631f3ede4af695607b86b6dbc1deab5c7c03e509064876fe3ef19dece3d4` |
| `sheets/power.kicad_sch` | `2198b871ddb96f5a76e871e69a09702da47867551399ca45d5df103a62c30087` |
| `dp-link-gate-hw.kicad_pro` | `1d34d4e79a06e595256c8bdf157fc7a1cf0637da61290d2f5524ef5ba8042d20` |
| `dp-link-gate-hw.kicad_dru` | `38c765098fb773c1d3a30bb056e3b527434f38705d7cf7fefc50bfc318a06e2b` |


<a id="f10-top-buck"></a>

## 2026-09-20 F10·Top 포트·벅 전원

기준 HEAD `9fdb520184c44064cd1c447593272dc3c60a544a`. 시작 시 `docs/03-pcb-placement.md`, `docs/05-pcb-drc-checklist.md`, `docs/build/05-buttons.md`, `docs/schematic-review.md`에 있던 미커밋 검토 기록을 보존했다. 회로 연결은 루트 전체 계층 넷리스트, 형상은 저장 PCB에서 확인했다. 이번 후속 요청에 따라 **J1/J2 모두 Top**으로 바꿨다. 이 절이 현재 검사 결과이며 앞선 0-warning 기록을 현재 결과로 사용하지 않는다.

### 반영한 개선

| 대상 | 실제 변경·측정 |
|---|---|
| DP 포트 | J1 F.Cu/180°, J2 F.Cu/0°, 반대 보드 가장자리를 향함. 80×45mm 외곽·홀·스택업 유지. GPU/IN 실크를 커넥터 옆으로 옮김 |
| DP 결선 | 제조사 커넥터 도면과 DP M/M 케이블 핀 표를 PDF로 확인. 양쪽 케이블을 합성하면 보드의 1↔12 등 교차가 필요함. Top 이동으로 핀 번호를 다시 뒤집지 않음. [근거·표](dp-port-mapping.md) |
| 메인 링크 | 각 신호 33.980~45.980mm/비아 1개 → **24.298mm/비아 0개**, 전부 F.Cu. 쌍내 길이차 계산 정밀도 내 0 |
| F10 CH340 | U4를 위로 3mm 이동. C9→VCC16 **12.171→2.125mm**, C10→V3(4) **7.727→2.025mm** 직선 배치·연결. 각각 짧은 GND 귀환, VCC/V3 공통 +3V3 유지 |
| AUX 출력 | U1→K1 NO P/N 구리 합 13.580/18.292mm 및 비아 0/2 → 실제 경로 **9.405/9.405mm, 비아 0/0**. 중앙 결합 구간과 대칭 릴레이 팬아웃 |
| 나머지 AUX | GPU/모니터 구간을 분리 재배선하고 각 통과 경로 P/N 비아 수를 맞춤. GND 리턴 비아 7개 추가. GPU 차이 0.5704mm, 모니터 차이 0.472535mm와 J2 국소 리턴 비대칭은 남음 |
| USB | J3 A 패드→U4 공통 경로 7.349/7.349mm, 비아 0/0. B 패드 분기는 10.639/9.679mm, 비아 0/2. 이전보다 단축했으나 양 방향 실물 시험 필요 |
| 전원부 | AP2112→**AP63203WU-7 / C780769**. L1 **VLS5045EX-4R7M / C307876** 4.7µH와 C12/C13 100nF 추가. C2/C3/C6를 **CL31A226KAHNNNE / C12891** 22µF/25V/1206으로 변경. FB 감지 경로와 전원 분배 분리 |
| ESP 공급 | C3→U3 VCC 경로 **33.778→16.539mm**, 최소 폭 **0.5→0.6mm**, 현재 비아 0개. L1 출력 주 경로는 0.8mm |
| 검사 | `.kicad_dru`에 폭·최소 간격·길이·비아·ESP 전원·비아 홀 규칙 추가. 평행 최대 간격·분기 실제 경로·디커플링·BOM 대조는 `scripts/verify_hardware.py`로 재현 |

전후 길이는 패드 중심의 평면 기하 측정이다. 분기 넷 총합·패드 진입 보정·비아 수직 길이의 구분과 모든 경로 수치는 [배선 기록](04-pcb-routing.md)에 있다. 내부층 GND fill을 ≤0.1mm 간격으로 샘플링해 메인 링크/AUX 출력 아래 평면을 확인했다. 나머지 미포함 지점 144개는 모두 신호 비아 antipad(중심에서 최대 0.500mm)이며 원격 평면 슬롯은 발견하지 못했다. 전자기 해석은 아니다.

외부 **5V DC / 1A MIN** 실크, DP20 각 NC, RETURN19/CONFIG13/14 별도 직결, 무전원 릴레이 우회, U2 5V와 GPIO4 LOW의 HPD 개방은 유지했다. R3/R17을 되살리지 않았다. U5와 추가 전원부를 제외한 모든 기존 부품 핀의 넷은 수정 전과 동일함을 별도로 비교했다.

### 전원 계산과 남은 여유 확인

3.3V 평균 예산 135mA, 송신 typ 기반 225mA, 모듈 공급 여유+주변 부하 535mA를 구분하고 총 600mA를 연속 부하 시험 상한으로 잡았다. AP2112는 300mA에서 손실 0.51W/θJA 단순 온도 상승 94°C라 부족한 열 여유를 개선했다. 새 벅은 효율 85% 가정에서 600mA 출력 손실 약 0.349W, F1 입력 약 0.598A다. F1의 50°C hold는 0.77A, 70°C는 0.61A이므로 외부 1A 전원만으로 고온 운용을 승인하지 않는다.

설계·시험 환경 목표는 주변 0~50°C다. 실제 PCB 열저항, WiFi 피크, MLCC의 DC bias 유효 용량, 케이스 내부 F1 국부 온도는 미측정이다. [상세 계산·부품·데이터시트](power-budget.md)와 [측정 지점·합격 기준](bench-validation.md)을 따른다.

### 최종 정적 검사와 미완료 항목

KiCad CLI 10.0.6. ERC `2026-09-20T01:55:12 KST`, refill·저장 DRC `2026-09-20T02:10:01 KST`.

| 항목 | 결과 |
|---|---|
| 루트 계층 넷리스트 | 54개 부품, 연결 넷 49개, NC 넷 32개 |
| ERC | 오류 0 / 경고 0 / 제외 위반 0, exit 0 |
| zone refill DRC | **오류 0 / 경고 2 / 미연결 0 / schematic parity 0 / 제외 위반 0**, exit 5 |
| DRC 경고 내용 | GPU connector→NC skew 0.5704mm, K1 COM→J2 skew 0.472535mm. 둘 다 목표 0.127mm 초과. 숨기거나 완료 처리하지 않음 |
| 부품·패드 | 회로도/PCB/CSV 54개 값·풋프린트·Manufacturer/MPN/LCSC 일치. 고유 번호 핀 238개, 번호 있는 물리 패드 247개 대조, 불일치 0 |
| 독립 배선 검사 | 구조 오류 0. GPU의 같은 줄기를 쓰는 두 경로와 MON 한 경로의 목표 초과 3행 출력. `--strict-targets`는 예상대로 exit 1 |
| 반증 | 사본의 J2 핀 교환, C9 10mm 이동, ESP 전원 폭 축소, 벅 VIN 오연결, 메인 링크 비아 추가, 결합 간격 확대 **6건 모두 검출**. native DRC도 0.18mm 폭 변이를 검출 |
| 간격·비아 | 결합 구간 실측 gap ML/AUX 약 0.130mm, USB 약 0.150mm. 비아 홀과 SMD 패드 사각형 사이 0.1mm 여유 독립 검사 위반 0 |
| 위치 출력 | 임시 SMD CSV 54개 모두 Top, BOM 참조 집합 일치, K1/K2 포함, 마운팅 홀 제외 |
| 계층 구조 | 루트+하위 5개 시트, 고유 페이지 1~6, 배치 심볼 117개(전원 심볼 포함)의 프로젝트/계층 경로 일치 |
| 시각 확인 | 변경 Power 시트 PDF와 PCB Top 렌더 확인. 새 전원 부품 번호와 GPU/전원 실크 정리. 일부 기존/새 부품 3D 모델은 없음 |
| **GUI 저장·재열기** | **미완료. Mac이 잠겨 native UI 접근 불가.** 마지막 직접 파일 편집 후 열기→저장→닫기→재열기와 자동 복구 알림을 아직 확인하지 못함. CLI와 인스턴스 검사는 대체 근거가 아님 |

`.kicad_pro`는 시작 시점과 동일하다. ERC 기존 무시 4개(`single_global_label`, `four_way_junction`, `simulation_model_issue`, `footprint_filter`), DRC 기존 무시 5개(`missing_courtyard`, `track_not_centered_on_via`, `tuning_profile_track_geometries`, `footprint_filters_mismatch`, `footprint_type_mismatch`)를 유지했다. 새 무시/제외는 없다. `--severity-all`은 무시 검사를 켜지 않는다. Courtyard 검사 범위의 한계 때문에 실제 외형·높이·조립 간격은 DFM에서 확인한다.

AUX 경고, J2 국소 리턴, USB B 분기, 실물 시험, 제조 임피던스 승인, 마지막 GUI 확인이 남아 있으므로 **제조 승인본이 아니다.** HBR3·HPD 인식·전원 전환·역급전·WiFi 열·USB 다운로드는 정적 통과로 처리하지 않았다. 커밋·푸시·발주와 승인 제조 산출물 생성은 하지 않았다. 과거 `production/20260604/`는 변경하지 않았다.

### 재현

아래 모든 명령은 저장소 루트에서 실행한다. `pcbnew`를 제공하는 KiCad Python을 사용한다(macOS 설치 경로 예시). JSON의 오류·경고·미연결·패리티·ignored checks·제외를 읽는다. 마지막 strict 명령은 현재 남은 AUX 목표 때문에 실패해야 한다.

```bash
kicad_cli=/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli
kicad_python=/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3
review_dir=$(mktemp -d /tmp/dp-link-review.XXXXXX)
"$kicad_cli" sch export netlist --format kicadxml -o "$review_dir/netlist.xml" dp-link-gate-hw.kicad_sch
"$kicad_cli" sch erc --format json --severity-all --exit-code-violations -o "$review_dir/erc.json" dp-link-gate-hw.kicad_sch
"$kicad_cli" pcb drc --refill-zones --save-board --schematic-parity --all-track-errors --format json --severity-all --exit-code-violations -o "$review_dir/drc.json" dp-link-gate-hw.kicad_pcb
"$kicad_python" scripts/verify_hardware.py --netlist "$review_dir/netlist.xml" --output "$review_dir/hardware.json"
"$kicad_python" scripts/verify_hardware.py --netlist "$review_dir/netlist.xml" --strict-targets --output "$review_dir/strict.json"
```

이번 원시 보고서·임시 PDF/위치 CSV/렌더는 `/tmp/dp-link-f10-20260920/`에 있다. 감사 스크립트 JSON은 입력 파일 해시·측정 경로·구리 합·기준 평면 샘플·가장 가까운 GND 비아를 함께 기록한다. 과거 PCB는 `--measure-only`로 구조 강제 없이 비교할 수 있다. KiCad Python의 wxApp 초기화 경고는 출력됐으나 네이티브 읽기와 측정은 완료했다.

아래 SHA-256은 2026-09-20 02:10 정적 검사 시점 원본이다. 이후 실크 위치 조정은 다음 절에 기록한다:

| 파일 | SHA-256 |
|---|---|
| `dp-link-gate-hw.kicad_pcb` | `13b6adbd08b33ebd00df9f06d369c81425b3d1a4d47bdb66bbc6fb7677632368` |
| `sheets/power.kicad_sch` | `270551f973faeaf3fb6bf595d724f856e992a3e002c2bc1683451ba1f54fe07a` |
| `dp-link-gate-hw.kicad_dru` | `e98150528924d50dc073c322ae106304bdb496481ca5a9f6b7be8bebfd32c968` |
| `dp-link-gate-hw.kicad_pro` | `1d34d4e79a06e595256c8bdf157fc7a1cf0637da61290d2f5524ef5ba8042d20` |
| `docs/parts/lcsc-selection.csv` | `97800a5426467e65e5c93eb9cbf7d7a381f89fd868bafe6d443ba274d351a3b0` |
| `libraries/DPLinkGate.pretty/L_TDK_VLS5045EX.kicad_mod` | `0f471261df58561794ee292f3f69be435d7d28847518503961fb621451230374` |


<a id="silkscreen-20260920"></a>
## 2026-09-20 실크 텍스트 위치 정리

작업 시작점은 `ac71032`이며 기존 미커밋 변경은 없었다. 실크 텍스트 61개를 검토하고 부품 번호 11개와 보드 문구 5개의 위치만 변경했다. 글자 크기·선폭·내용과 전기적 설계는 그대로 유지했다. 조정 범위와 간격 확인 방법은 [실크 배치](03-pcb-placement.md#2026-09-20-실크-간격-정리)에 기록했다.

KiCad CLI 10.0.6, `2026-09-20T11:18:59 KST` 최종 DRC:

| 검사 | 결과 |
|---|---|
| Zone refill·저장 후 DRC | 오류 0 / 경고 2 / 제외 위반 0, exit 5 |
| 실크 관련 위반 / 미연결 / schematic parity | 각각 0 |
| 남은 경고 | 기존 AUX GPU 0.5704mm, AUX MON 0.4725mm skew 목표 초과 2건 |
| 무시 설정 | 기존 5개 유지; `.kicad_pro`와 `.kicad_dru`는 바이트 단위 동일 |
| 변경 범위 대조 | 실크 텍스트 위치 속성을 제외한 PCB 전체 구문 트리가 수정 전과 동일. 구리·패드·풋프린트 배치·존 fill도 동일 |
| 평면 간격 확인 | 텍스트/텍스트, 텍스트/해당 면 패드 및 정의된 부품 외형 0.25mm 미만 0건; 텍스트/실크 윤곽 0.15mm 미만 0건 |
| 시각 확인 | 최종 F.SilkS + F.Mask 2D 출력, Top/Bottom 3D 렌더 확인 |
| 문서 | `git diff --check`, 갱신 문서의 로컬 링크 확인 |

회로도와 BOM은 수정하지 않았으며 이번 실크 작업에서는 ERC를 다시 실행하지 않았다. 앞 절의 회로도 GUI 저장·재열기 미완료와 실물 시험, AUX 관련 미해결 항목은 계속 유효하다. 이번 결과는 제조 승인 판정이 아니다. 커밋·푸시·발주는 하지 않았다. 임시 검사 JSON과 렌더는 `/tmp/dp-link-silk-20260920/`에 있다.

2026-09-20 후속 요청으로 뒷면 이모티콘 실크 `(-_-)zzZ` 한 개를 제거했다. PCB 구문 트리 대조로 해당 텍스트 객체 외 변경이 없음을 확인했다. 2026-09-20T12:21:01 KST zone refill·저장 후 DRC는 오류 0 / 기존 AUX 경고 2 / 제외 위반 0 / 미연결 0 / schematic parity 0이며, 기존 무시 5개를 유지했다.


## 2026-09-20 LED·버튼 실크 개선

기준 `52c3698`, 시작 시 미커밋 변경 없음. LED 표시는 PWR/IO2/IO12, 버튼은 BOOT/RESET/USER로 정리했다. 버튼 글자 높이를 1.05→1.2mm, 선폭을 0.18mm로 통일했다. LED 기능 표시는 높이 1.0mm/선폭 0.18mm다. SW1~3·LED2/3 Reference는 F.Fab으로 옮겨 앞면 중복 표시를 줄였다. [표시 의미·배치](03-pcb-placement.md#led버튼-기능-표시)를 따른다.

루트 전체 계층 넷리스트를 새로 추출해 LED의 전원/GPIO와 버튼 연결을 대조했다. KiCad CLI 10.0.6, `2026-09-20T12:24:51 KST` zone refill·저장 DRC는 **오류 0 / 기존 AUX skew 경고 2 / 제외 위반 0 / 미연결 0 / schematic parity 0**(exit 5)이다. 실크 관련 위반은 0, 기존 무시 5개 유지. `.kicad_pro`/`.kicad_dru`는 바이트 단위 동일하다. PCB 구문 트리 대조에서 앞면 기능 텍스트 6개와 Reference 레이어 5개 외 변경이 없다. 구리·배치·패드·뒷면 실크도 유지했다.

텍스트 간, 해당 면 패드·정의된 부품 외형과 0.25mm 미만, 실크 윤곽과 0.15mm 미만 간격은 각각 0건이다. 최종 앞면 2D 및 3D를 확인했고 `git diff --check`와 변경 문서의 로컬 링크 검사도 통과했다. 회로도·BOM 무변경이며 ERC 재실행은 생략했다. 기존 AUX 및 실물/GUI 검증 미완료 상태는 유지한다. 커밋·푸시·발주는 하지 않았다. 임시 보고서·렌더는 `/tmp/dp-link-controls-20260920/`에 있다.
