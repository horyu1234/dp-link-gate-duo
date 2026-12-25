# 회로도 검토 이력

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](README.md)

> **최신 수정·검증은 [2026-09-20 12절](#f10-resolution)입니다.** F10 디커플링 개선, DP 두 포트 Top 이동, AUX 재배선과 벅 전원을 반영했습니다. AUX 목표 경고 2건과 마지막 GUI 확인·실물 시험은 미완료입니다. 1~11절은 각 시점의 원본·검토 이력이며 현재 연결은 [전체 배선](wiring.md)을 따릅니다.

**최초 검토 당시 판정: 해당 파일 그대로의 제작·정상 동작 승인 불가.** 아래 1~7절은 최초 문서 대조 기록이고, 같은 날 추가한 [8절 기능 검수](#functional-review)는 부품 규격과 실제 PCB 패드까지 확인한 후속 결과다. 기존의 “확인 전” 항목 중 U3·U4·D1·Q1/Q2·UART는 후속 결과를 우선한다.

확인일: 2026-09-19. 도구: KiCad CLI 10.0.3.
기준 커밋: `9babd98cfabbaddc60a1374674673b833e8f109d` 위의 저장된 작업 디렉터리.
시작 시 `.kicad_pro`에 기존 미커밋 변경이 있었으며, 그 설정으로 ERC를 실행했다. 회로도·PCB·프로젝트 설정은 이번 작업에서 변경하지 않았다.

## 1. 직접 확인한 범위

- 루트 1개와 하위 5개 `.kicad_sch`에서 전체 계층 XML 넷리스트를 추출했다.
- 전원 심볼을 제외한 부품은 52개다: Power 16, DP 2, AUX/HPD 13, MCU 18, Buttons 3.
- Value·심볼 식별자·Footprint를 각각 기록하고 연결 넷 48개와 NC 단자 28개를 [wiring.md](wiring.md)에 옮겼다.
- `.kicad_pcb`의 외곽, 부품 레이어, 스택업과 `.kicad_pro`의 net class를 읽었다. DRC·길이·임피던스 검증은 실행하지 않았다.
- U1/U2의 제어 진리표와 U1 패키지 정보는 TI 데이터시트에 대조했다.

연결 확인은 제조사 규격 적합성이나 실물 성공의 증거가 아니다. PCB 실장 부품의 실제 품번, 모니터 인식, 링크 속도·해상도, 자동 다운로드, ESD, 발열, 전원 과도 시험은 이번에 확인하지 않았다.

## 2. 문서에서 정정한 연결

| 항목 | 저장된 회로도에서 확인한 내용 |
|---|---|
| DP 메인 링크 | 4개 차동쌍 / 8개 신호선. 핀 1~12 전체를 12 lane이라고 부르지 않음 |
| DP 19번 | J1.19↔J2.19만 `Net-(J1-RETURN)`에 연결; GND 넷과 별도 |
| U4 | CH340X. 1=UD+, 2=UD−, 3=GND, 4=RTS#, 5=CTS# NC, 6=TNOW/DTR#, 7=VCC, 8=TXD, 9=RXD, 10=V3 |
| U4 전원 | 7번은 +5V_USB. 10번은 C10만 연결하고 +3V3와 분리 |
| U1 | 6=OE#, 9=S GND, 7=D−, 8=D+, 3/4=NC |
| U2 | 3=NC GND, 4=COM HPD_GPU, 6=IN HPD_EN |
| U3 | RST# 1번 NC. EN은 3번이며 SW2가 제어 |
| USER LED | GPIO12→R18→LED3. GPIO12는 NC가 아님 |
| LED2 | 3.3V→R12→LED2→GPIO2, LOW 점등 |
| 자동 리셋 | Q1/Q2 emitter가 각각 GND인 독립 NPN. 교차 결합 아님 |
| 전원 보호 | F1은 VBUS 직렬, D3/C1은 F1 뒤 레일과 GND 사이 병렬 |
| PCB 보조 정보 | Edge.Cuts 80×45mm, J1 B.Cu / J2 F.Cu, 4층 0.2104mm prepreg |

## 3. 현재 남아 있는 불일치와 미검증 항목

이 항목은 문서에서 회로도를 조용히 고쳐 표현하지 않기 위해 기록한다. 해결 완료로 표시하지 않는다.

### U1 부품 번호와 풋프린트

회로도와 PCB 모두 `TS3USB221ARSER`에 `Package_SO:TSSOP-10_3x3mm_P0.5mm`가 지정되어 있다. [TI TS3USB221A 데이터시트](https://www.ti.com/lit/ds/symlink/ts3usb221a.pdf)의 RSE 패키지는 **UQFN-10 2×1.5mm**다. 현재 지정 풋프린트와 제조사 패키지의 불일치가 확인된다. 실제 구매/실장 부품을 확인한 뒤 부품 또는 풋프린트 변경을 결정해야 한다. 이번에는 어느 쪽도 수정하지 않았다.

### D1 부품 값과 심볼

Value는 `ESDA6V1-5SC6`인데 라이브러리 식별자와 심볼 설명은 `EasyEDA:USBLC6-2SC6` / `USBLC6-2SC6`다. 1=AUX_MON_P, 6=AUX_MON_N, 3=GND, 2/4/5=NC라는 배선은 확인했다. 두 부품을 같은 내부 구조나 같은 핀 기능으로 간주하지 않는다. 실제 부품·캐시 심볼·랜딩 패턴 대조가 필요하다.

D2/D3 역시 Value와 별개로 양방향 `Device:D_TVS` 심볼을 사용한다. 현재 핀 연결은 기록했지만 실물 부품의 극성과 보호 적합성은 확인 전이다.

### Q1/Q2와 자동 다운로드

심볼 `Q_NPN_BCE`는 1=B, 2=C, 3=E이며 두 E는 GND다. Value는 MMBT2222A, 풋프린트는 SOT-23이다. 실제 제조사의 MMBT2222A 핀 번호와 일치하는지는 별도 대조가 필요하다.

이 배선에서는 base HIGH가 collector를 LOW로 당기는 방향으로 해석된다. 기존 문서의 active-LOW 진리표, NodeMCU 교차 결합 회로와 동일하다는 설명, esptool 기본 시퀀스 호환 보장은 근거로 사용할 수 없다. R17 4.7kΩ→GND에 따른 CH340X 모드·출력 방식과 실제 리셋 파형도 확인 전이다. 수동 버튼이 있다는 사실만으로 자동 다운로드 성공을 보장하지 않는다.

### UART 전압과 공급 능력

CH340X VCC는 5V이고 ESP VCC는 3.3V다. R13/R14 1kΩ 직렬저항은 확인했지만 이것만으로 레벨 변환이 검증되지는 않는다. TXD 출력 전압과 ESP 입력 허용값을 실제 부품 데이터시트/실측으로 대조해야 한다. LDO·릴레이·PTC 소비전류와 발열 및 USB 공급 전류도 이번에 측정하지 않았다.

### 계층 핀 방향

- Power `UART_TX_ESP=output`, `UART_RX_ESP=input`: UART 실제 흐름과 반대인 메타데이터.
- AUX_GPU=input, AUX_MON=output 등의 표기: 실제 AUX의 양방향 통신을 표현하지 않음.
- HPD_GPU=input, HPD_MON=output 등의 표기: 모니터→GPU 흐름과 다름.
- Buttons는 수동 접점이지만 세 라벨 모두 output으로 저장되어 있음.

현재 메타데이터를 [계층 핀 표](wiring.md#hierarchy)에 보존했다. 문서 갱신 중 회로도 핀 유형은 변경하지 않았다. 핀 유형 미지정이 많으므로 ERC 오류 0을 모든 방향/드라이버 검사의 성공으로 해석하지 않는다.

### 기타 유지된 상태

U3 RST#는 NC이고 DP RETURN은 보드 GND와 별도다. J3는 GCT USB4105 풋프린트이며, U3는 ESP-12E 이름의 풋프린트, 릴레이는 TQ2SA-3V 이름의 풋프린트를 쓴다. 이름 차이만으로 호환/비호환을 확정하지 않고 발주품과 대조한다.

무전원 시 U1/U2의 GPU 쪽 핀이 넷에 남는 구조이므로 fail-close 경로 존재와 실제 무전원 투명 동작을 구분한다. 전원 인가/제거 과도 상태, 릴레이 전환, 누설/역급전, AUX 통신, HPD 이벤트는 실물 시험 대상이다.

## 4. ERC 결과

현재 설정의 활성 검사, 오류와 경고를 대상으로 실행했다.

| 심각도 / 유형 | 개수 |
|---|---:|
| 오류 | 0 |
| 경고: `pin_to_pin` | 65 |
| 경고: `endpoint_off_grid` | 30 |
| 전체 경고 | 95 |

핀 유형 경고 65개는 모두 `unspecified` 핀과 다른 핀의 조합이다. 연결 그리드 경고 30개는 루트 시트의 와이어 끝점이다. 이 수치만으로 와이어 단선이나 전기적 고장을 확정하지 않는다.

보고서 `ignored_checks`에는 `single_global_label`, `four_way_junction`, `simulation_model_issue`, `footprint_filter`가 있다. 따라서 풋프린트 적합성 검사까지 전부 통과한 결과가 아니다. 기본 보고서에는 제외 처리된 위반을 포함하지 않는다. 경고를 지우기 위해 검사 기준을 완화하지 않았다.

<a id="reproduce"></a>
## 5. 재현 명령

macOS에서 저장소 루트 기준으로 실행한다. 다른 환경에서는 `kicad_cli`를 해당 설치 경로로 바꾼다. 하위 시트가 아닌 루트 회로도를 입력한다.

```sh
kicad_cli=/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli
"$kicad_cli" version
"$kicad_cli" sch export netlist --format kicadxml \
  -o /tmp/dp-link-current.net.xml dp-link-gate-hw.kicad_sch
"$kicad_cli" sch erc --format json \
  -o /tmp/dp-link-current.erc.json dp-link-gate-hw.kicad_sch
```

`sch erc` 기본 종료 코드 0은 위반 0의 뜻이 아니다. 보고서의 심각도와 개수를 읽는다. 자동 게이트에는 `--exit-code-violations`, 제외 위반까지 감사할 때는 `--severity-all`을 명시한다. 이번 수치는 기본 error/warning 보고서 기준이다.

## 6. 과거 산출물과 현재 상태

기존 2026-06-04 문서에는 DRC 0/미연결 0과 JLCPCB 발주가 기록되어 있다. 그 기록은 당시의 보고이며 이번에 재실행하거나 주문 상태를 조회한 결과가 아니다. `production/20260604/`의 BOM·거버·드릴·임피던스 요청서는 이 문서 갱신과 함께 수정하지 않았다.

현재 PCB DRC, 제조사 임피던스 계산, 실제 조립·보드 시험은 별도 검증으로 남는다.

## 7. 원본 파일 식별

아래 SHA-256은 문서 갱신에 사용한 파일 내용이다. 같은 커밋이어도 작업 디렉터리의 설정 변경 여부를 구분하기 위해 기록한다.

| 파일 | SHA-256 |
|---|---|
| `dp-link-gate-hw.kicad_pcb` | `b51cca9aca759f2949b4ea9f414ccfa39e806ea7463bb47bfcda0c82e807f1db` |
| `dp-link-gate-hw.kicad_prl` | `45477cb48b0e10e3aeadf291ebc52831b58d78f6ee19b4ebce747645b6b07adc` |
| `dp-link-gate-hw.kicad_pro` | `f0980a4a3cd939b2001d1a79be9ee79749a50dac2cdcd006cb94e485b1dd0670` |
| `dp-link-gate-hw.kicad_sch` | `cd67986936d6949f181b0c8b57bd4f3469244c8717aed49e1333ac5ae428076d` |
| `sheets/aux_hpd_switch.kicad_sch` | `636ac3d3b5a7d76b97d7c4e572e77b489f243bcb454d0839025981d265e9fb61` |
| `sheets/buttons.kicad_sch` | `ebea16165380d74c4d15f0cb2accd72e3a4d79b878eb25e0e6738732c28c596e` |
| `sheets/dp_passthrough.kicad_sch` | `baad4e34898a4aa1d0bcdc26965ebb1512ff005610bef840c65b6b2e030d32ed` |
| `sheets/mcu.kicad_sch` | `563f59625bf86e525bb68850775f2f69bbeb67dd6a96da76fea006486a53446f` |
| `sheets/power.kicad_sch` | `6d347137143b4421f71e9910f69447039b0498b3b4f3387dcf15620e9b752eca` |
| `~dp-link-gate-hw.kicad_pro.lck` | `013766f9f17369ecc5ca1c2278ecd77f5faf45c2d7c838e4cd63b683cb60b3d8` |

<a id="functional-review"></a>
## 8. 2026-09-19 추가 기능 검수

기준 커밋: `143470860746cdaa0fe21180fcfac0b1e0f7a457`. 시작 시 작업 디렉터리는 깨끗했다. KiCad CLI **10.0.6**으로 전체 계층 넷리스트, ERC, zone refill 후 DRC 및 schematic parity를 실행했다. 회로도·PCB·프로젝트 규칙·과거 제조 산출물은 변경하지 않았다. PCB와 `.kicad_pro`의 SHA-256은 7절과 동일하다.

판정은 **설계 파일·제조사 문서 대조 결과**다. 실제 조립품 관찰, 통전, 파형 측정 또는 DP 인증 시험은 하지 않았다. 아래 부품을 BOM대로 실장하는 조건에서 발생하는 문제를 기록한다.

### 8.1 우선 수정할 문제

#### F1 — U3 회로도와 PCB의 패드 번호 체계가 다름

회로도는 `RF_Module:ESP-12F` 심볼과 `RF_Module:ESP-12E` 풋프린트를 지정하지만, 저장된 PCB는 `EasyEDA:WIFIM-SMD_ESP-12F-ESP8266MOD`를 사용한다. 이름 차이뿐 아니라 **동일 번호가 서로 다른 물리적 단자를 가리킨다**. KiCad 표준 패턴은 9~14번이 모듈 하단 6개 단자이고, 현재 PCB 패턴은 17~22번이 그 위치다.

Ai-Thinker의 [ESP-12F 규격서 V1.1, 11~12쪽](https://aithinker-static.oss-cn-shenzhen.aliyuncs.com/docs/_media_old/esp8266/docs/esp-12f_%E8%A7%84%E6%A0%BC%E4%B9%A6.pdf)의 측면 16단자 번호와 현재 PCB 위치를 대조하면 다음과 같다. 회로도의 핀 번호와 제조사 측면 단자 번호를 혼용해서는 안 된다.

| 기능 | 현재 PCB의 해당 물리적 단자 | 현재 연결 | 필요한 연결 |
|---|---|---|---|
| 모듈 GND | 패드 9, (164.65, 123.30)mm | NC | GND |
| 모듈 GPIO15 | 패드 10 | NC | 부팅용 풀다운 |
| 모듈 GPIO2 / GPIO0 | 패드 11 / 12 | NC / NC | 풀업 및 BOOT 제어 |
| 모듈 GPIO4 / GPIO5 | 패드 13 / 14 | NC / NC | HPD_EN / AUX_EN |
| 모듈 RXD | 패드 15, (176.65, 123.30)mm | GND | CH340 TXD 경로 |
| 모듈 TXD | 패드 16 | GPIO15용 R9 풀다운 | CH340 RXD 경로 |

회로도가 GPIO0·GPIO4·GPIO5·RXD·TXD라고 부르는 18~22번 넷은 PCB에서 모듈 하단 flash 관련 단자로 간다. 모듈의 본래 GND는 연결되지 않고 RXD에 GND가 걸리므로 정상 전원·부팅·제어를 기대할 수 없다. 심볼과 풋프린트의 물리 핀 매핑을 통일하고 PCB를 다시 연결해야 한다. 단순한 풋프린트 이름 변경으로 해결되지 않는다.

#### F2 — U1과 U4는 발주 품번의 패키지가 현재 랜드패턴과 맞지 않음

| 부품 | 현재 회로도·PCB 풋프린트 | 제조사 규격 | 영향 |
|---|---|---|---|
| U1 TS3USB221ARSER | TSSOP-10, 3×3mm, 0.5mm 피치 | RSE UQFN-10, 2×1.5mm, 0.5mm (이전 0.4mm 기록 정정) 피치 | 해당 부품을 현재 패드에 정상 실장할 수 없음 |
| U4 CH340X | SOIC-10, 3.9×4.9mm, 1.0mm 피치 | MSOP-10, 몸체 폭 3.0mm, 0.5mm 피치 | 핀 간격부터 달라 정상 실장할 수 없음 |

근거: [TI TS3USB221A Rev. C](https://www.ti.com/lit/ds/symlink/ts3usb221a.pdf)의 RSE 패키지 도면, WCH CH340 데이터시트의 패키지 표 2쪽. WCH 원문 배포처는 [제조사 다운로드 페이지](https://www.wch-ic.com/downloads/CH340DS1_PDF.html)이며, 이번에는 [WCH 문서 사본 V3C](https://www.lcdwiki.com/res/PublicFile/CH340C_en.pdf)을 내려받아 그림과 표를 읽었다. CH340X의 핀 기능 번호 1~10은 현재 회로도와 맞지만 패키지는 맞지 않는다.

#### F3 — D1에 BOM의 USBLC6-2SC6을 실장하면 AUX P/N이 단락됨

D1은 Value가 `ESDA6V1-5SC6`이고 MPN·LCSC 번호는 `USBLC6-2SC6` / `C7519`다. 현재 회로도와 PCB 모두 1=AUX_MON_P, 6=AUX_MON_N, 3=GND, 2/4/5=NC다.

[ST USBLC6-2 Rev. 7의 1쪽 내부 연결도](https://www.st.com/resource/en/datasheet/usblc6-2.pdf)에서 **1과 6은 같은 I/O1**, 3과 4는 같은 I/O2, 2는 GND, 5는 VBUS다. 따라서 MPN대로 실장하면 AUX_MON_P와 AUX_MON_N이 부품 내부에서 직접 연결되어 AUX 통신이 성립하지 않는다. 릴레이가 NC로 우회해도 모니터 측 D1은 연결되어 있으므로 영향을 피하지 못한다.

Value대로 ESDA6V1-5SC6을 실장하는 경우에도 [ST의 내부 연결도](https://www.st.com/resource/en/datasheet/esda6v1-5sc6.pdf)의 공통 GND 단자는 2번이므로 현재 3번 GND/2번 NC 배선은 맞지 않는다. 실제 보호소자 하나를 확정하고 내부 연결·핀·용량·전압을 기준으로 회로와 구매 정보를 함께 수정해야 한다.

#### F4 — Q1/Q2의 collector/emitter가 MMBT2222A 핀맵과 반대

현재 심볼과 PCB는 1=base, 2=GPIO0 또는 EN, 3=GND다. [Nexperia MMBT2222A 데이터시트 1쪽](https://assets.nexperia.com/documents/data-sheet/MMBT2222A.pdf)은 1=B, **2=E, 3=C**다. 따라서 해당 MMBT2222A를 실장하면 E가 제어 대상, C가 GND로 연결된다. 역방향 동작에서 일부 전류가 흐를 수 있어도 정방향 전류 이득·포화 전압에 근거한 정상 풀다운으로 승인할 수 없다. BOM에 제조사/세부 품번이 비어 있으므로 발주품을 확정한 뒤 물리 패드까지 바로잡아야 한다.

#### F5 — 핀맵을 바로잡아도 Q2의 리셋 논리가 기본 RTS 동작과 반대

정상 NPN 핀맵을 전제로, 현재 독립 NPN 구성은 RTS# HIGH → Q2 ON → ESP_EN LOW다. WCH V3C 15쪽은 기본 RTS#를 HIGH로 설명한다. 따라서 기본 상태가 MCU 비활성화 방향이다. [esptool 문서](https://docs.espressif.com/projects/esptool/en/latest/esp8266/advanced-topics/boot-mode-selection.html)는 RTS/DTR의 True를 물리 LOW로 정의한다. 현 회로는 일반적인 자동 다운로드 경로의 EN 극성과 맞지 않으며 두 신호 동시 활성화 시 reset을 방지하는 결합 회로도 없다.

R17 4.7kΩ→GND는 WCH V3C 6쪽의 **open-source DTR enhancement mode** 선택과 일치한다. 이 모드의 기본 DTR는 구동하지 않고 외부 저항으로 LOW가 된다. R17 자체를 미확인 모드나 곧바로 오류로 취급하지 않는다. Q1/Q2 핀맵과 별개로, 부팅·포트 열기/닫기·다운로드·정상 실행에 필요한 DTR/RTS 논리를 다시 설계하고 실제 파형으로 확인해야 한다.

#### F6 — 5V CH340 TXD를 3.3V ESP 입력에 직렬저항만으로 연결

U4.7=5V이고 U4.8 TXD→R13 1kΩ→ESP RXD다. WCH V3C 8쪽의 5V 전기 특성은 VOH 최소 VCC−0.6V, 즉 5V에서 **4.4V**다. [Espressif 공식 FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/hardware-related/hardware-design.html)는 ESP8266이 5V tolerant가 아니라고 명시한다. Ai-Thinker 규격서도 I/O HIGH 상한을 3.6V로 제시한다.

1kΩ 직렬저항은 고임피던스 입력의 정상 HIGH 전압을 3.3V로 만들지 않는다. 내부 보호 경로에 전류를 흘리는 방식도 규격에 맞는 레벨 변환으로 볼 수 없다. U3 패드 매핑을 고친 뒤에도 남는 별도 문제다. CH340을 3.3V로 구동하는 방식(VCC와 V3 처리 및 전류 예산 포함)이나 명시적인 레벨 변환 회로를 검토해야 한다.

### 8.2 추가 설계 검토 및 실물 시험

- **U2의 전환 중 HPD 접지:** [TS5A3160](https://www.ti.com/lit/ds/symlink/ts5a3160.pdf)은 make-before-break다. NC=GND, NO=모니터 HPD 경로이므로 릴레이 여자 상태에서 IN 전환 중 두 접점이 겹쳐 모니터 HPD가 잠깐 GND로 연결된다. 데이터시트의 3.3V 조건은 겹침 시간 typ. 7ns, 전체 온도 조건 최대 15ns다. 외부 출력의 순간 전류를 계산/측정하거나 break-before-make 구조를 검토해야 한다. 이 사실만으로 실물 손상을 단정하지 않는다.
- **무전원 우회:** U1에는 VCC=0에서 I(OFF) 최대 ±2µA, U2에도 powered-off isolation 및 누설 규격이 있다. 무전원 핀이 연결되어 있다는 이유만으로 IC가 반드시 HPD/AUX를 클램프한다고 판정하지 않는다. 전원 상승/하강 중간 전압, 릴레이 지연·바운스, 외부 장치 파형은 별도 시험이다. 현재 D1 문제는 이 누설 규격과 무관하게 먼저 해결해야 한다.
- **전원 예산:** TQ2SA-5V는 [Panasonic 정격](https://na.industrial.panasonic.com/products/relays-contactors/mechanical-signal-relays/signal-relays/series/119572/model/119942)상 140mW이므로 두 코일의 명목 전류는 합계 56mA다. ESP의 500mA 공급 능력 권고와 USB-UART·LED까지 고려하면 500mA PTC 하나만으로 공급 능력이 보장되지 않는다. [AP2112](https://www.diodes.com/datasheet/download/AP2112.pdf) 600mA 정격과 5→3.3V에서의 실제 열 허용 전류를 구분해야 한다. 예를 들어 3.3V 부하 300mA일 때 LDO 손실은 약 0.51W라는 계산이며, 실제 전류·온도 측정값은 아니다.
- **RST# NC:** ESP8266의 reset에는 내부 풀업이 있고 Espressif는 EN reset도 지원한다. RST# NC만으로 부팅 불가라고 단정하지 않는다. 정확한 ESP-12F 내부 회로와 전원 상승 시 EN 지연은 추가 확인한다.
- **D2/D3 및 기타 패키지:** 실제 제조사/완전한 발주 품번이 없는 보호소자는 이름만으로 극성·패키지·클램프 적합성을 승인하지 않는다. USB 커넥터 실장 규격, 릴레이 랜드 치수, 부품 방향도 제조 전 확인 대상이다.
- **신호 품질:** 메인 링크 4쌍의 저장 트랙 길이는 각 P≈22.2165mm, N≈22.2041mm이고 각 선에 via 1개가 있다. 평면 트랙 합산 길이 차이는 약 0.0124mm이며 via 수직 길이·패드·커넥터 내부 길이는 포함하지 않는다. AUX는 분기와 P/N 경로 비대칭, USB는 D+ via 0개/D− via 2개가 있어 실제 속도와 파형 기준 검토가 필요하다. 이 측정은 임피던스·아이 다이어그램·DP 링크 속도 인증을 대신하지 않는다.

### 8.3 이번에 확인된 연결과 검사 결과

- 전체 계층: 부품 52개, 연결 넷 48개, NC 단자 28개.
- 메인 링크 4쌍 동일 핀 직결, J1/J2.20 각각 NC, UART TX/RX 교차 연결을 넷리스트에서 확인했다. UART 방향 메타데이터 문제는 남는다.
- 48개 연결 넷의 `(Ref, pad)` 소속 집합은 회로도와 PCB에서 모두 일치했다. 자동 넷 이름의 `/`와 `{slash}` 표기 차이는 집합 비교에 영향을 주지 않는다. **같은 번호로 잘못 연결된 실제 부품 핀**은 이 검사로 잡히지 않으며 U3·D1·Q1/Q2가 그 예다.
- [Panasonic TQ 문서의 표면실장 TOP VIEW 도면, PDF 14쪽](https://industry.panasonic.com/ac/cdn/e/control/relay/signal/catalog/mech_eng_tq.pdf)에서 코일 1(+)/10(−), COM 3/8, NC 2/9, NO 4/7을 확인했다. 현재 전기 연결과 일치한다. 풋프린트 이름에 3V가 들어 있다는 이유만으로 5V 릴레이와 전기적으로 불일치한다고 판정하지 않는다.

| 검사 | 오류 | 경고 | 제외 처리된 위반 | 결과 |
|---|---:|---:|---:|---|
| ERC, severity-all | 0 | 95 | 0 | pin_to_pin 65, endpoint_off_grid 30 |
| PCB DRC, zone refill 후 | 4 | 13 | 0 | hole_clearance 4, silk_edge_clearance 7, silk_overlap 6 |
| PCB 미연결 | 0 | 0 | 0 | 미연결 항목 0 |
| Schematic parity, 별도 집계 | 0 | 9 | 0 | U3 풋프린트/데이터시트 2, REF** 중복 3·추가 4 |

DRC 오류는 J3의 NPTH와 A1/B12 및 A12/B1 패드 사이 간격 **0.1944mm < 설정 0.2500mm**다. 중첩 패드 때문에 4개로 보고되며 물리 위치는 좌우 2곳이다. 현 규칙의 실패이고 제조사가 실제로 불가능하다고 확인한 결과는 아니다. 규칙을 낮춰 통과시키지 않았다. REF** 관련 7개 parity 경고는 네 모서리의 mounting-hole 풋프린트에서 발생한다.

ERC의 무시된 검사는 4절과 같다. DRC는 `missing_courtyard`, `track_not_centered_on_via`, `tuning_profile_track_geometries`, `footprint_filters_mismatch`, `footprint_type_mismatch`를 무시한다. `--severity-all`은 제외 처리 위반을 포함하지만, 설정상 무시된 검사를 다시 켜는 옵션은 아니다.

첫 sandbox 실행은 macOS `_RegisterApplication`/wx UI 초기화에서 SIGABRT로 중단했다. 같은 DRC 명령을 sandbox 밖에서 실행해 보고서를 얻었다. `--save-board`는 사용하지 않았다. 읽기용 pcbnew API는 wxApp assertion 메시지를 출력했지만 패드·트랙 추출과 비교를 완료했다. 회로도 넷리스트, CLI parity와 함께 대조했으며 원본 파일 변경은 없다.

보고서는 저장소 정책에 따라 `/tmp/dp-link-review-20260919/`에 생성했다. 다시 실행할 때의 명령은 다음과 같다.

```sh
kicad_cli=/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli
mkdir -p /tmp/dp-link-review-20260919
"$kicad_cli" version
"$kicad_cli" sch export netlist --format kicadxml \
  -o /tmp/dp-link-review-20260919/current.net.xml dp-link-gate-hw.kicad_sch
"$kicad_cli" sch erc --format json --severity-all \
  -o /tmp/dp-link-review-20260919/current.erc.json dp-link-gate-hw.kicad_sch
"$kicad_cli" pcb drc --format json --severity-all --schematic-parity --refill-zones \
  -o /tmp/dp-link-review-20260919/current.drc.json dp-link-gate-hw.kicad_pcb
```

### 8.4 수정 후 통과해야 할 기능 시험

1. 실제 주문 부품의 핀·패키지와 PCB 패드를 대조하고, U3 GND와 D1 AUX P/N 단락 여부를 무전원 연속성 검사로 확인한다.
2. 전류 제한 전원으로 5V·3.3V, ESP EN/GPIO0/2/15, CH340 TXD의 전압을 확인한 뒤 부팅과 수동·자동 다운로드를 시험한다.
3. USB 포트 열기/닫기 및 전원 인가/제거 시 EN·GPIO0·HPD와 릴레이 전환 파형을 측정한다.
4. USB 무전원 우회, 전원 ON 연결/해제, 목표 GPU·모니터·케이블 조합에서 AUX 통신·DP 링크를 시험한다. 필요한 펌웨어는 이 저장소에 없다.
5. WiFi 송신/다운로드 부하에서 전원 강하·LDO 온도·PTC를 확인하고, 수정된 최종 PCB로 ERC·zone refill·DRC·parity를 다시 수행한다.

## 9. v1.1-dev 수정

2026-09-19 사용자 요청으로 실제 회로도·PCB·라이브러리와 LCSC 선정을 변경했다. [수정 내용·최신 검사·발주 조건](revision-v1.1.md)을 참조한다. 8절의 F1~F6은 수정했고, 실물 시험은 아직 수행하지 않았다.

<a id="v11-audit"></a>
## 10. v1.1-dev 재검토 — 2026-09-19

기준 커밋 `f896b6c`. 시작 시 작업 디렉터리는 깨끗했다. 전체 6개 시트와 새로 추출한 계층 넷리스트, PCB 패드·트랙, 부품 선정표, 제조사 자료를 대조했다. **ERC/DRC는 통과했지만 정상 동작·제작 승인은 보류한다.** 아래 F7~F9는 수정 전 F1~F6과 별개인 현재 설계의 문제다. 이번에는 검토 문서만 갱신하고 회로도·PCB·라이브러리·검사 설정은 변경하지 않았다.

### 10.1 우선 수정할 항목

#### F7 [P1] — DP 케이블 두 개를 연결하는 암–암 보드의 메인 링크 핀 매핑

**관측:** `sheets/dp_passthrough.kicad_sch`와 PCB에서 J1/J2의 메인 링크는 1→1, 3→3, 4→4, 6→6, 7→7, 9→9, 10→10, 12→12다. README의 사용 구성은 `GPU → DP 케이블 → J1 → 보드 → J2 → DP 케이블 → 모니터`다.

**외부 근거:** [SECOMP/ROLINE DP-DP M/M 케이블 도면](https://www.secomp-international.com/media/pdf/xxx/11/1104/11045811/11045811_en_data_scmp.pdf)의 Pin Assignment는 메인 링크를 1↔12, 3↔10, 4↔9, 6↔7로 교차한다. [Black Box 암–암 DP 커플러](https://www.blackbox.com/en-us/store/product/detail/video-coupler-displayport-female-to-displayport-female/va-dp-cpl)도 1~12번을 반전한다고 명시한다. 케이블 도면은 공개 검색에 보존된 제조사 문서 본문을 확인했으며 원본 다운로드는 확보하지 못했다.

**판정:** 표준 케이블의 교차를 두 번 통과하면 현재 보드에서는 GPU와 모니터의 같은 번호 핀이 연결된다. 단일 표준 케이블과 다른 레인 순서·극성이 된다. 예를 들어 GPU.1은 `케이블 → J1.12 → J2.12 → 케이블 → 모니터.1`로 가지만 정상 단일 케이블에서는 모니터.12로 가야 한다. AUX/HPD가 정상이어도 메인 링크 training이나 화면 출력이 실패할 수 있다. GPIO 제어나 케이블 방향 교환으로 고칠 수 없고, 임의 GPU/모니터의 자동 보정을 전제해서도 안 된다.

두 표준 케이블을 유지할 경우 보드의 신호 매핑은 아래와 같아야 한다. 양면 실장이나 풋프린트 미러는 패드 번호 사이의 전기적 매핑을 바꾸지 않는다.

| J1 핀 | 현재 J2 핀 | 필요한 J2 핀 |
|---:|---:|---:|
| 1 | 1 | 12 |
| 3 | 3 | 10 |
| 4 | 4 | 9 |
| 6 | 6 | 7 |
| 7 | 7 | 6 |
| 9 | 9 | 4 |
| 10 | 10 | 3 |
| 12 | 12 | 1 |

넷리스트에서 보드 매핑을 추출하고 양쪽 케이블 매핑을 합성한 검사에서 **8개 신호 모두 단일 케이블 매핑과 불일치**했다. 메모리 내 보드 매핑만 위 교차로 바꾼 경우 **8개 모두 일치**했다. 이는 연결 논리 검사이며 실제 케이블 연속성이나 링크 실측은 아니다. 회로도와 PCB를 함께 수정하고 연결 검사를 다시 해야 한다. 기존 문서의 “같은 핀 직결 확인”은 현 상태 기록이지 그 설계가 올바르다는 판정이 아니다. DP20 각각 NC와 AUX/HPD 핀 매핑은 이 교차 변경의 대상이 아니다.

#### F8 [P2] — U2의 3.3V 전원이 HPD 최대 입력을 포괄하지 않음

**관측:** U2 TS5A3160의 V+(5)=+3V3, NO(1)=K2 NO를 통한 모니터 HPD, COM(4)=GPU HPD다. 전압 제한이나 레벨 변환 회로는 없다.

**외부 근거:** [TI TS5A3160 §6.3/§6.6](https://www.ti.com/lit/ds/symlink/ts5a3160.pdf)의 권장 아날로그 신호 범위는 **0~V+**다. [TI DisplayPort 전기 조건 Table 23](https://www.ti.com/lit/an/slla067c/slla067c.pdf)은 HPD HIGH를 **2.25~3.6V**로 제시한다.

**판정:** 3.3V보다 높은 정상 HPD 입력은 현재 U2의 보장 범위를 벗어난다. 로컬 LDO 오차·전압 강하도 여유를 줄인다. 절대 최대값 V+ + 0.5V와 V+=0일 때의 power-off isolation은 전원이 켜진 상태의 범위를 확장하지 않는다. 이 사실이 즉시 파손을 뜻하지는 않지만 정상 모니터 전체와의 호환성을 보장할 수 없다.

외부 HPD 최대 전압과 로컬 전원 최저값을 포괄하고, 전원 OFF 절연도 유지하는 스위치/버퍼 또는 전원 구성을 선정해야 한다. U2를 단순히 5V로 옮길 경우에도 GPIO4의 HIGH 보장값과 U2 VIH, 전원 전환을 다시 계산해야 한다. R17 1k는 접점 중첩 전류 제한용이며 이 전압 범위 문제를 해결하지 않는다.

#### F9 [P2] — 일반 USB 호스트 suspend 중에도 릴레이 전류를 줄일 수 없음

**관측:** K1/K2 코일은 +5V_USB와 GND에 직접 연결돼 있고 차단 소자가 없다. U5 EN도 +5V_USB에 직결돼 있으며 LED1 역시 상시 부하다.

**외부 근거:** [Panasonic TQ2SA-5V](https://na.industrial.panasonic.com/products/relays-contactors/mechanical-signal-relays/signal-relays/series/119572/model/119942)의 정격은 5V/140mW다. 두 코일만 명목 약 **56mA**다. [USB-IF의 USB 2.0 suspend 전류 ECN](https://compliance.usb.org/index.asp?UpdateFile=Electrical)은 일반 버스 전원 장치의 suspend 최대 전류를 **2.5mA**로 정한다.

**판정:** 기본 전류를 제공하는 일반 PC USB 데이터 포트에서 VBUS를 유지한 채 suspend하면, CH340/ESP가 절전해도 코일만으로 제한을 초과한다. ESP 펌웨어만으로 해결할 수 없는 연결이다. 포트마다 즉시 전원이 끊긴다고 단정하지는 않지만, USB-UART를 포함한 일반 USB 버스 전원 제품으로는 적합하지 않다.

호스트 suspend에 연동한 부하 전원 관리 또는 별도 전원을 검토하고, suspend 때 릴레이가 NC로 돌아가 DP 연결이 복구되는 동작도 정의해야 한다. 전용 전원 어댑터/충전 전원 또는 Type-C의 별도 전류 광고를 이용하는 경우는 적용 조건이 다르다. 현재 CC 회로는 Rd뿐이며 그 광고를 판독하지 않는다.

### 10.2 추가 확인한 제작·실물 조건

- **릴레이 랜드 치수 불일치:** [Panasonic TQ 표면실장 도면, PDF 14쪽](https://industry.panasonic.com/ac/cdn/e/control/relay/signal/catalog/mech_eng_tq.pdf)의 SA 권장은 패드 1.0×2.94mm, 행 중심 간격 9.56mm다. 프로젝트 라이브러리와 K1/K2 PCB 패드는 1.2×3.3mm, 중심 y=±5.08mm로 간격 10.16mm다. 패드 열 피치 2.54mm와 핀 기능은 맞지만 랜드가 권장안과 같지는 않다. 납땜 불가라고 확정하지 않고 lead 겹침·paste 양·실장 공정 승인을 요구한다. 자동 치환하지 않았다.
- **LDO 열 여유:** [AP2112 SOT25 데이터시트](https://www.diodes.com/assets/Datasheets/AP2112.pdf)의 무방열 θJA=184°C/W를 단순 적용하면 5→3.3V, 연속 300mA에서 0.51W/약 94°C 상승, 500mA에서 0.85W/약 156°C 상승이다. 실제 PCB 열저항·온도 측정이 아니므로 발열 불량을 확정하지 않는다. 600mA 전류 정격만으로 연속 공급을 승인할 수 없고, ESP 공급 피크·CH340·릴레이·PTC 디레이팅을 함께 확인해야 한다.
- **AUX 배선:** `/AUX_GPU_P`는 실제 폭 0.2mm/via 2개, `/AUX_GPU_N`은 0.1552mm/via 1개다. U1↔K1 NO 구간은 P 15.225673mm/via 0개, N 9.807209mm/via 2개로, 평면 선분 합 차이가 5.418464mm다. 쌍 배선과 기존 0.127mm 길이차 목표를 완료했다고 볼 수 없다. GPU/모니터 측 넷은 분기가 있으므로 전체 선분 합을 유효 경로 스큐로 사용하지 않았다. 실제 AUX 오류율·파형과 스택업을 확인해야 하며 이 수치만으로 1Mbps 통신 실패를 단정하지 않는다.
- **HBR3:** 메인 링크는 각 P 22.216535mm, N 22.204109mm, 각 신호 via 1개로 재확인했다. 짧은 길이차는 F7의 레인 매핑 오류를 상쇄하지 않는다. 매핑 수정 후 제조사 스택업/임피던스·커넥터 정격·두 케이블을 포함한 전체 채널 시험이 필요하다.
- **전원 전환·보호:** USB 인가/제거 중 릴레이 지연·바운스, 중간 전압의 U1/U2, HPD/3.3V 역급전, 자동 다운로드, WiFi 부하, 시스템 ESD는 미실행이다. U1/D1의 AUX 입력 범위와 실제 DC 바이어스·과도 파형도 실물로 대조해야 한다. RST NC나 외장 USB TVS 부재만으로 즉시 불량이라고 단정하지 않는다.

### 10.3 이번 실행에서 통과한 검사와 한계

| 검사 | 이번 결과 |
|---|---|
| 루트 계층 넷리스트 | 53개 부품, 연결 넷 48개, NC 넷 32개 |
| 회로도·PCB·선정 CSV | 53개 부품의 Manufacturer/MPN/LCSC 일치, 지정 풋프린트 일치 |
| 회로도↔PCB 패드 넷 | 번호 있는 패드 244개 대조, 불일치 0 |
| ERC 22:07:42 KST, KiCad 10.0.6 | 오류 0 / 경고 0 / 제외 위반 0 |
| zone refill DRC 22:09:13 KST, KiCad 10.0.6 | 오류 0 / 경고 0 / 미연결 0 / schematic parity 0 / 제외 위반 0 |
| 회로도 PDF / PCB 구리 형상 | 전체 6개 시트 렌더와 트랙·패드 형상 확인 |

ERC/DRC는 `--severity-all --exit-code-violations`, DRC는 추가로 `--refill-zones --schematic-parity --all-track-errors`를 사용했다. 무시 검사 ERC 4개/DRC 5개와 빈 제외 목록은 이전과 동일하다. `--severity-all`이 무시 검사를 켜 주는 것은 아니다. 첫 DRC는 sandbox의 macOS `_RegisterApplication`에서 SIGABRT로 끝났고, 같은 명령을 sandbox 밖에서 성공시켰다. `--save-board`는 사용하지 않았다.

U1의 핀/패키지와 OE# 논리, D1의 독립 IO3/5·GND4, CH340C의 VCC(16)/V3(4) 공통 3.3V 및 UART 교차, Q1/Q2의 교차 결합, C11 EN 지연, 부팅 스트랩, 릴레이 1(+)/10(−)·NC2/9·COM3/8·NO4/7, DP20 NC 분리를 현재 파일에서 확인했다. 이는 연결·부품 규격의 정적 확인이며 MCU 부팅이나 DP 표시 실측은 아니다. 과거 F1~F6을 현재 결함으로 다시 집계하지 않았다.

원시 보고서·렌더·계산 JSON은 `/tmp/dp-link-audit-20260919/`에 생성했다. PCB SHA-256은 `164991c22616bd0935cc48298a0a87384061df7afaca941d912695f0f3eb8f22`이며 회로도·설정의 해시는 [v1.1 기록](revision-v1.1.md)의 표와 동일하다. 제조 산출물이나 발주는 진행하지 않았다.

<a id="review-20260920"></a>
## 11. HPD 개방 수정본 재검토 — 2026-09-20

기준 커밋 `9fdb520`. 시작 시 작업 디렉터리는 깨끗했다. 저장된 전체 6개 회로도와 새 계층 넷리스트, PCB 패드·트랙, 프로젝트 검사 규칙, 선정 CSV를 대조했다. **이전 F1~F8의 연결 오류는 현재 파일에서 재현되지 않았다. 새로 확인한 제작 전 개선점은 F10의 CH340C 디커플링 배치다.** AUX 배선·전원 열 여유·HBR3와 전환 동작의 실물 검증은 여전히 남아 있어, 이 결과를 정상 동작 또는 제조 승인으로 해석하지 않는다.

회로도·PCB·라이브러리·검사 설정·과거 제조 자료는 변경하지 않았다. 이번 변경은 검토 기록과 관련 확인 문서뿐이다.

### 11.1 F10 [P2] — CH340C 전원 디커플링을 해당 핀 가까이 배치

**관측:** U4 VCC(16) 패드 중심은 `(145.555, 129.025)mm`, V3(4)는 `(149.365, 133.975)mm`다. C9/C10의 +3V3 패드 중심은 각각 `(156.475, 134.400)mm`와 `(156.475, 137.000)mm`다. 두 100nF가 U4 오른쪽에 모여 있고, VCC(16) 근처에는 로컬 바이패스가 없다.

| 전원 핀 | C9까지 직선 거리 | C10까지 직선 거리 |
|---|---:|---:|
| U4.16 VCC | 12.171mm | 13.522mm |
| U4.4 V3 | 7.123mm | 7.727mm |

거리는 **PCB 패드 중심 사이의 기하 측정**이며 실제 전류 루프 길이가 아니다. 전체 +3V3 커패시터를 대조해도 VCC(16)에 가장 가까운 것은 C9다. C3/C6 같은 LDO 출력 커패시터도 그보다 멀다. VCC/V3를 같은 3.3V 레일에 연결한 전기적 구성과 100nF 부품 값 자체는 맞다.

**외부 근거:** [WCH CH340 데이터시트](https://www.wch-ic.com/downloads/CH340DS1_PDF.html) V3C §7.1, 10쪽은 전원 디커플링 커패시터를 CH340의 해당 핀에 최대한 가깝게 배치하도록 요구한다. 제조사 문서의 [배포 사본](https://www.lcdwiki.com/res/PublicFile/CH340C_en.pdf)도 대조했다. 데이터시트의 C8/C9와 이 프로젝트의 C9/C10은 참조 번호가 다르다.

**판정과 조치:** 긴 공급·귀환 경로는 고주파 바이패스 효과를 낮추므로, USB 열거·UART 다운로드의 전원 노이즈 여유를 줄이는 배치다. 실제 오류나 오실로스코프 파형을 관측한 것은 아니다. C9를 VCC(16), C10을 V3(4) 바로 옆으로 분산하고 각 GND 귀환을 짧게 만드는 것을 제작 전 권장 수정으로 남긴다. 3.3V 공통 연결은 유지하며, 이동 후 zone refill DRC와 USB 열거·다운로드 시험을 수행한다.

### 11.2 남아 있는 항목의 현재 근거

| 항목 | 이번에 확인한 사실 | 판정 / 다음 확인 |
|---|---|---|
| AUX 배선 | U1.8→K1.4 P 넷 트랙 합 **13.580167mm / via 0개**, U1.7→K1.7 N 넷 **18.292046mm / via 2개**. 선분 합 차이 **4.711879mm**, 수직 via·패드·릴레이 내부 제외 | 기존 0.127mm 길이차 목표를 만족했다고 볼 수 없고 두 신호의 층 전환도 비대칭이다. 1Mbps AUX 실패를 이 수치만으로 단정하지 않는다. 쌍 배선·기준 평면을 정리하고 AUX 읽기/쓰기와 파형을 검증한다 |
| U5 열 여유 | 5→3.3V에서 3.3V 부하 200mA/300mA이면 LDO 손실은 각각 약 **0.34W/0.51W** | [AP2112 SOT25의 무방열 θJA=184°C/W](https://www.diodes.com/datasheet/download/AP2112.pdf)를 단순 적용한 온도 상승은 약 **63°C/94°C**다. PCB 실측값이나 ESP의 실제 연속 소비전류가 아니다. WiFi 송신과 USB-UART 동작 중 온도·전압을 측정하고 필요하면 전원부를 변경한다. 외부 5V/1A 공급 조건은 이 열손실을 줄이지 않는다 |
| HPD·AUX 전환 | U2.5/C5=5V, U2.3=NC, HPD 신호 R3/R17 없음. 전원 OFF에서 NC 릴레이 우회, ON에서 GPIO4 LOW이면 HPD 개방 | 요청한 개방 구조와 일치한다. GPU의 해제 인식, 잔류 전압, 서로 다른 릴레이 전환 시점, 느린 전원 상승/하강과 brownout은 실물 시험 대상이다. VCC=0의 누설 규격만으로 중간 전원 상태를 보장하지 않는다 |
| HBR3 | ML0~3 P/N 트랙 합 각각 **33.979952 / 37.979952 / 41.979952 / 45.979952mm**, 각 쌍 내 차이 <0.000001mm, 신호당 F↔B via 1개 | 연결과 기하 대칭은 확인했다. 100Ω 제조 스택업, 커넥터 특성, 두 케이블을 포함한 채널 손실·반사와 8.1Gbps/lane 동작은 확인하지 못했다 |

AUX의 GPU/모니터 측 넷은 분기가 있어 전체 트랙 합을 유효 경로 스큐로 사용하지 않았다. USB D±도 커넥터 A/B 패드 분기를 포함하므로 넷별 총 길이 차이를 곧바로 USB 스큐 결함으로 판정하지 않았다.

[TI TS3USB221A §5.3](https://www.ti.com/lit/ds/symlink/ts3usb221a.pdf)와 [TPD2E2U06 §6.3](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf)의 신호 권장 범위는 0~5.5V다. 실제 AUX 바이어스·undershoot는 측정하지 않았으므로 전 범위 호환성은 미검증으로 유지한다. [TS5A3160 §6.5](https://www.ti.com/lit/ds/symlink/ts5a3160.pdf)의 5V 공급 조건에서 VIH 최소는 2.4V이며, [ESP-12F의 VOH 최소 0.8×VIO](https://aithinker-static.oss-cn-shenzhen.aliyuncs.com/docs/_media_old/esp8266/docs/esp-12f_%E8%A7%84%E6%A0%BC%E4%B9%A6.pdf)를 적용하면 정상 3.3V에서 2.64V로 제어 가능하다. VIO=3.0V에서는 2.4V로 여유가 사라지므로 전원 과도 확인을 생략하지 않는다.

### 11.3 재실행한 검사

KiCad CLI **10.0.6**. ERC는 `--severity-all --exit-code-violations`, DRC는 여기에 `--refill-zones --schematic-parity --all-track-errors`를 사용했다. PCB 저장 옵션은 사용하지 않았다.

| 검사 | 결과 |
|---|---|
| 전체 계층 넷리스트 | 51개 부품, 연결 넷 47개, NC 넷 33개 |
| 부품 정보 | 회로도·PCB·CSV의 51개 Manufacturer/MPN/LCSC 및 지정 풋프린트 일치 |
| 패드 연결 | 번호 있는 PCB 패드 240개와 넷리스트 대조, 불일치 0. KiCad의 `{slash}` 이스케이프를 정규화해서 비교 |
| ERC, 00:26:50 KST | 오류 0 / 경고 0 / 제외 위반 0 |
| zone refill DRC, 00:27:33 KST | 오류 0 / 경고 0 / 미연결 0 / 회로도 불일치 0 / 제외 위반 0 |
| 독립 연결 검사 | DP 교차, AUX/HPD·릴레이, U1/U2/D1 핀, CH340 전원·UART, NPN B/E/C·부팅 스트랩·다이오드 극성 통과 |
| 연결 검사 반증 | 메모리 사본의 Q1 E/C, D1 IO/GND, U3 GND/RXD, J2 메인 링크 1/12, U2 5V/U4 3.3V 교환 **5건 모두 실패 감지**. 원본은 변경하지 않음 |
| 시각 확인 | 새로 출력한 전체 6개 회로도와 PCB 양면 트랙·패드 확대 확인 |

ERC 무시 검사는 기존 `single_global_label`, `four_way_junction`, `simulation_model_issue`, `footprint_filter` 4개다. DRC는 `missing_courtyard`, `track_not_centered_on_via`, `tuning_profile_track_geometries`, `footprint_filters_mismatch`, `footprint_type_mismatch` 5개이며 제외 목록은 비어 있다. **`--severity-all`은 무시 검사를 활성화하지 않는다.** 규칙과 심각도는 변경하지 않았다. DRC 첫 실행은 sandbox에서 종료 코드 134로 끝나 같은 명령을 sandbox 밖에서 성공시켰다.

`.kicad_dru`에는 D1 패드 간격 규칙만 있고 AUX의 0.127mm skew 제한은 명시되지 않았다. 따라서 DRC 0이 문서의 모든 신호 품질 목표를 검사했다는 뜻은 아니다.

검토 원본 PCB SHA-256은 `c18a7f367bf55b4a29ee6a3ef3b5a586f8f6e339b30c44fbb51f497b4f8bdba8`이며 회로도·프로젝트 설정도 [HPD 개방 수정 기록](revision-v1.1.md#open-hpd-fix)의 해시와 일치한다. 원시 ERC/DRC JSON, 새 넷리스트, 연결 검사·측정 결과와 렌더는 `/tmp/dp-link-review-20260920/`에 보관했다. 실물·펌웨어·ESD·제조 DFM 시험은 미실행이다.

문서 대조 중 `docs/build/05-buttons.md`의 계층 라벨 `output` 설명이 현재 원본의 `passive`와 다른 것도 확인해 정정했다. 회로 연결이나 핀 유형을 변경한 것은 아니다.


<a id="f10-resolution"></a>
## 12. F10 후속 수정·Top 포트·전원 — 2026-09-20

사용자 요청으로 11절의 원본을 실제 수정했다. 작업 시작의 미커밋 F10 검토와 버튼 계층 설명 정정은 보존했다. [전체 변경·최종 검사](revision-v1.1.md#f10-top-buck)가 현재 결과다.

- **F10 배치 개선:** C9→VCC16 직선 거리 12.171→2.125mm, C10→V3(4) 7.727→2.025mm. 짧은 0.35mm 전원 배선과 각 로컬 GND 귀환. CH340 VCC/V3 공통 3.3V 유지.
- **Top 포트:** 두 커넥터 모두 Top, J1=GPU 180°/J2=모니터 0°. 실제 커넥터 도면과 DP M/M 케이블 PDF로 교차 매핑을 재확인했다. 메인 링크 각 24.298mm/신호 비아 0개. DP20 NC, RETURN19/CONFIG13/14 별도 직결 유지.
- **AUX:** 출력 U1→K1은 9.404532/9.404532mm, 비아 0/0으로 대칭화. GPU/모니터는 실제 분기 경로와 층 전환을 구분해 재배선했다. **0.127mm 목표 초과 GPU 0.5704mm/MON 0.472535mm**, J2 쪽 국소 GND 리턴 비대칭은 남는다. 전기 품질 통과가 아니라 개선 및 공개된 잔여 조건이다.
- **전원:** AP2112의 열 예산이 600mA 연속 시험 범위를 받치지 못해 AP63203 벅으로 변경. 핀맵·랜드·MPN·LCSC를 대조했다. [평균/송신/연속 예산과 PTC](power-budget.md)는 계산이며 WiFi 온도 실측은 없다.
- **검증:** 전체 54부품/49연결 넷/32NC. ERC 오류·경고 0. refill DRC 오류 0/경고 2/미연결 0/parity 0. 경고는 위 AUX 목표이고 새 무시·제외 없음. 원본 설정의 기존 무시 ERC 4/DRC 5는 유지했다.
- **GUI 제한:** 마지막 직접 회로도 편집 후 Mac 잠금 때문에 GUI 저장·닫기·재열기는 완료하지 못했다. 117개 배치 심볼의 계층 인스턴스와 6개 시트는 파일/CLI로 대조했지만 자동 복구 알림 없음의 증거로 대신하지 않는다.

길이·비아·USB·GND와 규칙의 적용 범위는 [배선 문서](04-pcb-routing.md), 장비가 필요한 측정 지점·합격 기준은 [실물 시험표](bench-validation.md)에 있다. 제조사 임피던스 승인, HBR3, HPD 개방 인식, 전환·역급전, USB 다운로드, 온도, DFM은 남아 있다. 커밋·푸시·발주는 하지 않았다.

<a id="precision-review-20260920"></a>
## 13. 현재 PCB 정밀 재검토 — 2026-09-20

검토 기준은 `52a59be205ae01659a1aaa6ee45464f57b022cb0`이며 시작 시 작업 트리는 깨끗했다. 현재 저장된 전체 6개 회로도, 새 계층 넷리스트, PCB, 프로젝트 규칙, 선정 CSV를 검토했다. **새로 확인된 치명적 오연결은 없지만, 정상 동작을 보장하는 제작 승인 상태는 아니다.** 아래 제조 공차·스택업 확인을 마친 소량 검증용 시제품과, 실물 검증을 마친 반복 제작을 구분한다. 실물 시험을 첫 시제품 제작 전에 완료할 수 있다는 뜻은 아니다.

### 13.1 이번에 실행한 검사

KiCad CLI 10.0.6. 원본 회로도·PCB·라이브러리·검사 설정은 변경하지 않았다. 원시 보고서·도면·렌더와 GUI 검증 사본은 `/tmp/dp-precision-review-20260920/`에 생성했다.

| 검사 | 현재 원본의 재실행 결과 |
|---|---|
| 루트 ERC, 13:23 KST | 오류 0 / 경고 0 / 제외 위반 0. 기존 무시 검사 4종 유지 |
| zone refill + all-track + schematic parity DRC, 13:24 KST | 오류 0 / 경고 2 / 미연결 0 / 회로도 불일치 0 / 제외 위반 0. 기존 무시 검사 5종 유지 |
| 부품·넷 | 부품 54개, 연결 넷 49개, 의도된 NC 넷 32개, 고유 번호 핀 238개 |
| 부품 대조 | 회로도↔PCB 값·풋프린트·핀 넷 일치. 회로도↔PCB↔CSV의 Manufacturer/MPN/LCSC 일치 |
| 독립 배선 검사 | 구조 오류 0. `--strict-targets`는 AUX 목표 초과 3행 때문에 exit 1: GPU의 공통 줄기를 포함한 두 경로와 MON 한 경로 |
| 기존 무시 DRC도 켠 임시 사본 | 오류 0, 일반 경고 4건과 parity 영역의 필터 경고 1건. 추가 내용은 J1/J2 혼합 실장 유형 2건, F1 풋프린트 이름 필터 1건 |
| GUI 왕복 | 원본과 동일한 사본을 열기→저장→닫기→재열기 완료. 자동 복구 알림·미저장 별표 없이 6개 시트 표시. 저장 전후 넷리스트/부품 동일 |

첫 DRC 실행은 샌드박스에서 보고서를 생성하기 전에 exit 134로 종료됐다. 같은 명령을 실행 가능한 환경에서 다시 수행해 위 JSON 결과를 확보했다. 이를 PCB 오류나 검사 통과로 대신 기록하지 않았다.

GUI 저장은 사본에만 수행했다. `power.kicad_sch`의 공백·숫자 표기·최상위 wire/junction 순서가 정규화됐으며 연결·부품 변경은 없었다. 원본의 GUI 미검증을 현재 파일과 동일한 사본으로 보완한 결과이고, 저장한 사본을 원본에 덮어쓰지 않았다.

추가 DRC의 J1/J2 경고는 SMD 신호 패드와 PTH 실드 고정 단자를 가진 커넥터를 SMD 속성으로 지정한 데서 발생한다. F1은 `*polyfuse* *PTC*`라는 심볼 필터와 `Fuse_1206_3216Metric` 이름의 불일치다. 이 세 경고를 오배선·단락으로 판정하지 않았으며 실제 단자·랜드와 조립 공정을 별도로 검토했다. 원본 심각도를 변경하거나 새 제외 항목을 넣지 않았다.

### 13.2 연결·부품·배선에서 확인한 내용

- **DP:** [FOXCONN 도면](https://static.chipdip.ru/lib/765/DOC042765265.pdf)의 component-side 핀 방향과 [SECOMP 케이블 핀 표](https://www.secomp-international.com/media/pdf/s11/11995811_en_data_scmp.pdf)를 이미지로 재대조했다. `1↔12, 3↔10, 4↔9, 6↔7` 교차, 각각 독립 NC인 DP20, 별도 RETURN19/CONFIG13/14, 공통 신호 GND/실드 연결이 유지된다. 메인 링크 8개는 각 24.298041mm, 신호 비아 0개이며 동일 쌍 길이가 같다.
- **AUX/HPD:** [TS3USB221A](https://www.ti.com/lit/ds/symlink/ts3usb221a.pdf)의 S=LOW와 OE# 동작, [TS5A3160](https://www.ti.com/lit/ds/symlink/ts5a3160.pdf)의 IN=HIGH→NO/LOW→NC를 현재 넷과 대조했다. U2는 5V 공급, NC는 미연결이고 GPIO4 LOW에서 HPD가 개방된다. U2의 5V 조건 VIH 최소 2.4V는 3.3V GPIO 제어와 양립한다. 제조사 power-off 누설 규격은 공급 0V 조건이며, 전원 상승·하강 중간 상태까지 보장하는 근거는 아니다.
- **릴레이:** [Panasonic TQ 도면](https://industry.panasonic.com/ac/cdn/e/control/relay/signal/catalog/mech_eng_tq.pdf)의 SA 권장 랜드 1.0×2.94mm/행 중심 9.56mm/피치 2.54mm, 단안정형 코일 1=+/10=−, NC2/9·COM3/8·NO4/7이 현재 패드·넷과 일치한다. D4/D5는 코일에 역병렬이다. 코일은 MCU가 아니라 5V 레일로 직접 구동한다.
- **3.3V 전원:** [AP63203](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf)의 FB1/EN2/VIN3/GND4/SW5/BST6와 현재 배선을 대조했다. 4.7µH, 입력 22µF, 출력 2×22µF, BST–SW 100nF 구성이다. [TDK 권장 랜드](https://product.tdk.com/en/system/files/dam/doc/product/inductor/inductor/smd/catalog/inductor_commercial_power_vls5045ex_en.pdf)와 L1의 1.5×4mm 패드/안쪽 간격 2.1mm도 일치한다. SW→L1은 약 2.072mm이고 FB는 출력 C3에서 별도 감지한다. 정격·연결 검토이며 제어 루프 안정성·효율·온도 실측은 아니다.
- **MCU/USB:** CH340C VCC16/V3(4)는 같은 3.3V, UART는 TX→RX, R23215는 GND다. [WCH 데이터시트](https://datasheet.lcsc.com/datasheet/pdf/e2f14e51aaa60c793f1f0cbc8a5d5faa.pdf?productCode=C84681)의 3.3V 연결 방식과 일치한다. C9/C10 전원 경로는 2.125/2.025mm다. ESP 공급 경로는 최소 0.6mm/16.539mm/비아 0개이며 GPIO0/2/EN 풀업, GPIO15 풀다운, DTR/RTS 교차 NPN 연결을 확인했다. USB-C의 A측 D±는 각각 7.349mm/비아 0개, B측 분기의 비아·길이 비대칭은 남는다.
- **보호·기구:** D1은 [TPD2E2U06 DRL](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf)의 3/5 독립 채널과 GND4에 연결한다. 80×45mm 외곽, 두 DP 포트 Top, 안테나 쪽 x=179.6~180mm의 전 동박층 배선·비아·zone 금지 영역을 확인했다. 일부 3D 모델이 생략돼 렌더만으로 실제 부품 높이·케이스 간섭까지 통과 처리하지 않았다.

### 13.3 F11 [P2] — DP 커넥터 도면과 제조 공차의 동등성 미확인

**관측:** FOXCONN 권장 PCB 도면은 두께 **1.60±0.05mm**를 지정한다. 현재 KiCad 명목 두께 **1.6062mm**는 그 범위 안이다. 그러나 [JLCPCB 기본 제조 공차](https://jlcpcb.com/capabilities/Capab)는 1mm 이상 PCB에 ±10%이며 1.6mm 주문의 허용 범위를 **1.44~1.76mm**로 설명한다. `1.6mm`라는 명목 두께만 선택하면 커넥터 도면의 1.55~1.65mm를 보장하지 못한다.

실드 PTH 슬롯도 도면은 폭 0.60mm/길이 2.20 및 1.70mm이고, 저장 PCB는 약 **0.70×2.30mm / 0.70×1.80mm**다. 위치·핀 방향은 맞지만 크기는 각 축에서 0.10mm씩 크다. 조립 여유를 위한 확대일 수 있으므로 삽입 불가나 확정 불량이라고 단정하지 않는다. 다만 제조사 권장 패턴과 완전히 동일하다고도 기록할 수 없다.

**조치:** 시제품 발주 전에 J1/J2 공급 도면과 완성 PCB 두께·완성 슬롯 치수·실드 납땜 공정을 조립 업체에 확인한다. 필요하면 완성 두께 공차를 별도 지정하거나 부품 공급자의 허용 범위를 확보한다. 원본 풋프린트를 추정으로 축소하거나 부품을 치환하지 않았다.

### 13.4 제작 판단과 남은 검증

| 항목 | 현재 판단 / 다음 단계 |
|---|---|
| 단락·누락·핀 매핑 | 이번 정적 검사에서 새 치명적 오연결 없음. 실제 조립품 연속성 검사는 별도 |
| AUX 잔여 경고 | GPU 0.570400mm, MON 0.472535mm로 프로젝트 목표 0.127mm 초과. J2 리턴 비아 거리 P/N 2.435/1.735mm, D1 스텁 차이도 남음. 길이차만으로 AUX 동작 불가라고 단정하지 않으며 목표 충족으로도 처리하지 않음 |
| HBR3 | 제조사 승인 스택업·실제 동박/마스크를 포함한 100Ω 계산, 커넥터 고주파 자료 또는 전체 채널 시험 미확보. 짧은 배선·동일 길이·DRC 0은 8.1Gbps 보장이 아님 |
| 5V/3.3V·열 | 외부 안정화 5V/1A 이상 조건 유지. 600mA 연속·0~50°C는 시험 목표다. C2/C3/C6 DC bias 유효 용량, WiFi 부하 스텝, PTC 국부 온도, 벅 안정성·열 여유 실측 필요 |
| 전원 전환·HPD | K1/K2의 시간차·바운스, 공급 중간 전압의 U1/U2 상태, HPD 개방 후 GPU 해제 인식·역급전 미검증 |
| 펌웨어 | 저장소에 제어 펌웨어 없음. 전원 ON 기본 GPIO4 LOW는 HPD 개방이므로, 조립품에 5V만 공급하면 바로 화면이 나오는 제품으로 볼 수 없음 |
| 제조·실장 | F11 공차, 최신 BOM/CPL 회전·수량·실장 가능 여부, 마스크·실크, 거버/드릴/paste 최종 검토 필요. 검토 후 제공된 이번 발주 색상은 아래 13.5의 Green/White를 따름. 과거 `production/20260604/`는 현재 PCB 발주에 사용 금지 |

**소량 검증용 시제품:** F11·DFM·부품 매칭과 제조 스택업/임피던스 조건을 먼저 확정하고, AUX 잔여 편차를 공개된 시험 항목으로 유지하는 조건에서 진행을 검토할 수 있다. **정상 동작이 확인된 제품의 반복 제작:** [실물 시험표](bench-validation.md)의 전원·다운로드·AUX/HPD·HBR3 검증 후 판단한다. 이번 검토에서 실물 통전·파형·ESD/EMC 시험, 발주, 커밋·푸시는 수행하지 않았다.

검토 PCB SHA-256: `b55640c94e6666d329fe354921b2de0ad138427dfd520c9cc6383a21482617e2`. 원본 설계 파일은 검토 시작 해시와 동일하다.

### 13.5 사용자 제공 JLCPCB 발주 옵션 재평가

2026-09-20 사용자가 10장, 4층/1.6mm, JLC04161H-7628, 외층 1oz/내층 0.5oz, 임피던스 제어 ±10%, FR-4 TG135, Green/White, 유연 HASL, Plugged via, Flying Probe, 생산 파일 확인 Yes 조건을 제공했다. 전체 옵션은 [README 발주 사양](../README.md#planned-jlcpcb-prototype-order--2026-09-20)에 기록했다. 파일명은 `dp-link-gate-hw-production_Y27`이며 실제 업로드 파일은 이번 검토에서 대조하지 못했다. PCB·회로도·규칙의 해시는 앞선 검사와 동일해 문서 수정 후 ERC/DRC를 중복 실행하지 않았다.

**판정:** 스택업·층수·동박·외곽·비아 홀 조건은 현재 PCB와 맞으며, 제조사 CAM·실장 조건 확정 후 검증용 시제품 10장 제작은 진행할 수 있다. 옵션 선택만으로 제작품의 정상 동작이나 HBR3를 보장하지 않는다. 다음은 발주 조건에서 추가로 확인할 내용이다.

- 임피던스는 허용오차뿐 아니라 메인 링크/AUX 차동 100Ω, USB 차동 90Ω, 적용 넷·층·기준 GND를 함께 전달해야 한다. [JLCPCB 재질 안내](https://jlcpcb.com/blog/glass-transition-temperature)의 계산기 재질 가정과 선택 TG135를 혼동하지 말고, 실제 재질 기준 계산·보정을 확인한다. TG135 부적합이나 TG155 선택만으로 적합을 단정하지 않는다.
- [JLCPCB 표면처리 안내](https://jlcpcb.com/help/article/jlcpcb-surface-finish)에 따라 U1 UQFN 0.5mm 피치와 D1 미세 패드 실장은 ENIG를 권장한다. 선택값은 유연 HASL로 그대로 기록했으며, 유지한다면 해당 풋프린트의 실장 DFM 수용 여부를 확인한다.
- F11 완성 두께·실드 슬롯·납땜 공정, 최신 BOM/CPL·릴레이 조달과 실제 업로드/제조사 생산 파일 대조가 남는다. `Confirm Production file: Yes` 단계에서 확인한다.
- Flying Probe는 연속성 검사이며 임피던스·프로토콜 시험이 아니다. 일반 Inspection Report 옵션 No만으로 임피던스 쿠폰/TDR 시험·보고서 제공 여부를 판정하지 말고 별도로 확인한다. AUX 경고 2건과 전원·HPD·HBR3 시험은 첫 시제품 조립 후 평가한다.
