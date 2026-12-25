# 3.3V 전류·열 예산 — 2026-09-20

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](README.md)

현재 회로는 AP63203 벅 전원이다. **아래는 계산과 데이터시트 해석이며 보드 전류·온도 실측이 아니다.** 외부 안정화 **5V DC / 1A 이상**, J3에서 4.75~5.25V를 공급하는 조건이다. 1A는 공급 능력 하한이며 9V/12V 입력 허용 표시가 아니다. F1 뒤 +5V_USB는 U2의 5V 사양을 적용할 수 있도록 부하 중 4.5V 이상을 유지해야 한다. PC USB suspend 적합성을 상시 운용 조건으로 요구하지 않는다.

## 부하 예산

[Espressif ESP8266EX](https://documentation.espressif.com/0a-esp8266ex_datasheet_en.html)의 평균 80mA, 802.11b 송신 170mA는 **typical**이며 ESP-12F 모듈의 보장 최대값이 아니다. 외장 flash는 보수적으로 20mA를 따로 잡았다. [Espressif 전원 설계 FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/hardware-related/hardware-design.html)의 500mA 이상 공급 능력 권고는 실제 상시 소비전류와 구분한다.

| +3V3 부하 | 예산 (mA) | 해석 |
|---|---:|---|
| ESP8266 | 평균 80 / 송신 170 | 제조사 typ; 업무·듀티에 따라 달라짐 |
| 모듈 flash | 20 | BOM별 최대값이 아닌 설계 예비량 |
| CH340C | 12 | 3.3V 동작 최대 Icc; [WCH](https://www.wch-ic.com/downloads/CH340DS1_PDF.html), [제조사 문서 배포본](https://www.lcdwiki.com/res/PublicFile/CH340C_en.pdf) |
| USB 풀업 부하 | 2.2 | 3.3V/1.5kΩ 상한 근사, Icc 외 여유 |
| LED2/3 | 14.05 | 2×3.3V/470Ω, LED Vf=0으로 잡은 보수적 상한 |
| EN/GPIO0/2/13 10k 풀업 | 1.32 | 모두 LOW로 당기는 경우 |
| GPIO15/AUX_EN/HPD_EN 10k | 0.99 | 모두 HIGH라고 잡은 상한; 실제 상태와 중복 가능 |
| NPN·GPIO/UART 구동 | 2.6 | 1kΩ/베이스 구동 예비량 |
| U1·누설 등 | 1 | 설계 예비량 |

ESP+flash 외 부하는 약 34.2mA이며 **35mA**로 반올림한다. 평균 예산 **135mA**, 송신 typ 기반 예산 **225mA**다. 500mA 모듈 공급 여유 + 주변 35mA = **535mA**를 포괄하도록, 전체 3.3V 레일의 연속 부하·부하 스텝 시험 상한을 **600mA**로 잡았다. ESP가 연속 600mA를 소비한다고 주장하는 값이 아니다. 이 상한에는 실제 보드 부하와 전자부하의 합이 포함된다.

+5V 직접 부하는 릴레이 코일 2개가 명목 56mA다. [Panasonic TQ](https://industry.panasonic.com/ac/cdn/e/control/relay/signal/catalog/mech_eng_tq.pdf)의 코일 저항 허용차 −10%와 5.25V를 적용하면 약 65.3mA, LED1은 Vf=0 상한 11.2mA다. U2와 기타 여유를 포함해 **80mA**로 잡았다. CC Rd 전류는 공급측 Rp에서 흐르므로 벅 출력 부하가 아니다.

## AP2112를 교체한 이유

[AP2112 데이터시트](https://www.diodes.com/datasheet/download/AP2112.pdf)의 SOT25 θJA=184°C/W를 참고하면 다음과 같다. 기존 작은 SOT-23-5에는 노출 방열 패드가 없고, 실제 PCB 열저항을 측정한 적도 없다.

| 3.3V 연속 부하 | (5−3.3)×I 손실 | θJA 단순 적용 온도 상승 | 주변 50°C일 때 추정 Tj |
|---:|---:|---:|---:|
| 135mA | 0.230W | 42°C | 92°C |
| 225mA | 0.383W | 70°C | 120°C |
| 300mA | 0.510W | 94°C | 144°C |
| 600mA | 1.020W | 188°C | 238°C — 정상 동작으로 해석 불가 |

600mA에서 dropout 250mV typ/400mV max보다 입력 여유는 크지만, 전압 여유가 열 여유를 보장하지 않는다. 송신 펄스에는 열 시정수도 작용하므로 위 정상상태 계산을 짧은 펄스의 실제 접합온도로 읽지 않는다. 연속 600mA 시험 범위를 확보하기에는 부적합해 벅으로 변경했다.

## 현재 부품·핀·PCB

| Ref | 제조사 / MPN / LCSC | 적용 |
|---|---|---|
| U5 | Diodes / AP63203WU-7 / C780769 | TSOT26, `Package_TO_SOT_SMD:TSOT-23-6`; 1 FB=+3V3, 2 EN·3 VIN=+5V_USB, 4 GND, 5 SW, 6 BST |
| L1 | TDK / VLS5045EX-4R7M / C307876 | 4.7µH ±20%, 비극성 1=SW/2=+3V3; `DPLinkGate:L_TDK_VLS5045EX` |
| C2/C3/C6 | Samsung / CL31A226KAHNNNE / C12891 | 22µF ±10% /25V/X5R/1206; 입력 1개, 출력 2개 |
| C12/C13 | YAGEO / CC0603KRX7R9BB104 / C14663 | 100nF/50V/X7R/0603; BST–SW / VIN–GND |

[AP63203](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf)의 3.3V 고정형 핀맵과 KiCad 심볼·패드 번호를 대조했다. C12는 BST와 SW 사이이며 출력 FB와 혼동하지 않는다. [TDK 도면](https://product.tdk.com/en/system/files/dam/doc/product/inductor/inductor/smd/catalog/inductor_commercial_power_vls5045ex_en.pdf)의 5×5×4.5mm 외형과 권장 1.5×4mm 랜드 두 개, 안쪽 간격 2.1mm로 프로젝트 풋프린트를 만들었다. Isat 4.4A / 온도 상승 기준 전류 3.2A / DCR 36mΩ±30%다. 이는 고온에서의 보장 포화 전류가 아니다.

4.7µH, 5V→3.3V, 1.1MHz에서 ΔIL≈0.217A, 출력 0.60A에서 피크≈0.709A다. L −20%, 주파수 −6%, Vin=5.25V 조건은 ΔIL≈0.315A, 피크≈0.758A다. 정상 부하에서는 인덕터 정격에 여유가 있으며, 단락 시에는 IC 전류 제한·인덕터 온도·PTC 동작을 별도 확인한다.

C2는 권장 입력 10µF보다 큰 명목 22µF, C3/C6는 권장 출력 2×22µF를 적용했다. [Samsung 제품 정보](https://product.samsungsem.com/cn/mlcc/CL31A226KAHNNN.do)로 정확한 MPN·정격·치수를 확인했다. **DC bias 곡선의 최악값은 확보하지 못했다.** 입력 유효 용량 ≥10µF@5V, 출력 합계 ≥22µF@3.3V를 검증 기준으로 삼고 허용차·온도·DC bias를 포함해 제조사 특성 또는 측정으로 확인한다. 명목 44µF를 그대로 유효 용량으로 계산하지 않는다.

입력 C13→VIN/GND 루프와 SW→L1, BST 루프를 짧게 배치했다. 출력 주 경로 0.8mm, C3→ESP VCC는 최소 0.6mm/16.539mm/비아 0개다. FB는 C3에서 따로 감지하며 감지선에서 로직 부하를 분기하지 않는다. GND는 4층 평면과 로컬 비아로 연결하지만 실제 방열 성능은 측정해야 한다.

## 손실·PTC·환경 범위

효율 **85%를 계산 가정**으로 두면 출력 1.98W에서 벅 전체 손실은 약 0.349W다. 이 손실을 전부 IC에 배정하는 보수적 근사와 데이터시트 θJA=89°C/W를 적용하면 상승 약 31°C, 주변 50°C에서 Tj 약 81°C다. θJA 시험 기판은 단층 FR4/2oz 최소 패드 조건이며 현재 보드는 4층/외층 1oz여서 실제 θJA가 같다는 보장은 없다. θJC를 외부 케이스 온도에 단순 곱해서 Tj를 판정하지 않는다. 효율 저하·스위칭 손실·열집중은 실측 대상이다.

Vin=4.5V에서 벅 입력 1.98/(4.5×0.85)=0.518A, +5V 직접 부하 0.080A를 합치면 F1 약 **0.598A**다. F1의 R1max=0.27Ω를 적용한 강하는 0.161V, 발열은 0.096W다. 케이블 강하·PTC 저항의 온도 상승분은 별도다.

F1은 **BHFUSE BSMD1206-100-6V / C883129**, 1A hold/1.8A trip을 유지했다. [제조사 BSMD1206 데이터시트 배포본](https://www.es.co.th/Schemetic/PDF/BSMD1206.PDF)의 100 등급 디레이팅은 다음과 같다.

| PTC 주변 온도 | hold 전류 | 0.598A / hold |
|---:|---:|---:|
| 25°C | 1.00A | 60% |
| 40°C | 0.84A | 71% |
| 50°C | 0.77A | 78% |
| 60°C | 0.69A | 87% |
| 70°C | 0.61A | 98% |
| 85°C | 0.48A | 초과 |

따라서 1A 표기만으로 고온 연속 부하를 승인하지 않는다. 현재 **주변 0~50°C를 목표 검증 범위**로 정하고, 케이스 내부 F1의 국부 온도에서 측정 전류가 hold의 80% 이하인지 확인한다. 불충족이면 허용 주변 온도를 낮추거나 전원·열 설계를 다시 변경해야 한다. [실물 시험표](bench-validation.md)의 전압·온도·부하 스텝 검증 전에는 제조 승인이 아니다.
