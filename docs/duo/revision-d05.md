# LGD-DP2 D05 변경과 검증

2026-12-25 설계 · 2026-12-26 최종 재검사 · **제작 보류**

[회로도](../../duo/link-gate-duo.kicad_sch) · [PCB](../../duo/link-gate-duo.kicad_pcb) · [배선표](wiring.md) · [BOM](bom.csv) · [시험 계획](validation.md) · [제작 전 재검토](preflight-d05.md) · [D06 후속 조치](revision-d06.md)

## D04에서 바꾼 부분

- HPD 신호선은 개방을 유지한다. 기존 5V 아날로그 스위치와 C6을 제거했다. [AQY212GS](https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy212gs) U2의 출력 접점은 V5와 연결되지 않는다. GPIO3 LOW 또는 무구동 시 접점을 열도록 설계했다. R13은 제어 입력에만 있다. R20 180Ω에 GPIO 3.3V와 LED 전형 1.32V를 가정하면 약 11mA다. 실제 출력 전압과 온도에 따른 LED 구동 여유를 확인한다. 오프 누설 최대 1µA와 기생 용량이 있으므로 떨어진 쪽의 HPD 전압, IRQ와 전원 전환 시 결합을 측정한다. [전환 순서](behavior.md)에 접점 열림 대기를 반영했다.
- D7·D8 보호 패드 앞에서 내부로 갈라지던 경로를 없앴다. D9~32 [TPD1E01B04DPLR](https://www.ti.com/lit/ds/symlink/tpd1e01b04.pdf)는 24선 각각에 전형 0.18pF를 더한다. 선택 경로의 양쪽 포트에 한 개씩 들어가며, 실제 패드와 비아까지 포함한 손실·반사는 미확인이다. D33~39 [TPD1E10B06DPYR](https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf)는 USB CC와 버튼 5개를 보호한다. 공통 GND와 실드 구조는 유지한다.
- 벅 AP63203과 L1을 유지하고 FB를 C10에서 별도 인출했다. F1과 D1 뒤에 [TPS22917DBVR](https://www.ti.com/lit/ds/symlink/tps22917.pdf)을 넣었다. 입력 C13 1µF, VIN–CT C14 1nF다. 표 7.6의 5V 전형 기울기 약 2.3mV/µs로 C7/C8 명목 22.1µF만 충전할 때 약 51mA다. 입력측 충전과 벅 기동 부하를 제외한 계산이다. 이 회로는 전압 상승을 늦추며 총전류를 고정값으로 제한하지 않는다. 별도 안정화 5V 전원으로 Wi-Fi 상시 송수신, RS-485 부하 및 케이스 내부 온도를 시험한다.
- U5 수신 출력을 GPIO20으로 옮겨 기본 UART TX와의 직접 충돌을 제거했다. OFF는 GPIO21로 옮겨 부트 TX 중 눌러도 R21 1kΩ을 거치게 했다. GPIO8 스트랩과 TX 겸용, RE# 상시 LOW, EN 공유는 유지했다. 펌웨어에서 UART 로그·에코와 내부 리셋을 처리해야 한다.

## 확인한 범위

KiCad CLI 10.0.9. 단일 루트 페이지 1을 GUI에서 열기·저장·재열기했으며 복구 안내가 없었다. 105개 위치(실장 95, 관측용 DNP 10), 101넷, 380핀을 BOM 및 PCB와 대조했다. 동일 번호의 여러 패드와 계층 UUID도 확인했다. ERC와 영역 재채움 DRC 오류·경고·제외 각각 0건, 미연결과 회로도 차이 0건이다. 기존 무시 항목 ERC 4종과 DRC 5종은 유지했다. 로컬 Fontconfig 경고와 독립 pcbnew의 wxApp 초기화 진단이 있었고 검사는 완료됐다.

[PCB 검사](pcb.md)의 길이·비아 조건과 기구 DXF가 유지됐다. 저장된 GND 영역 중심선 표본 검사는 전자기 해석이나 방전 시험을 대신하지 않는다. 2026-12-26 [케이스](../../mechanical/README.md)의 하판 각인을 D05로 변경하고 조립 외관, 하판, 미실장 [기판 앞면](pcb-top.png)과 [뒷면](pcb-bottom.png)을 다시 렌더링했다.

## 남아 있는 제작 조건

1. 세 포트의 13/14 CONFIG와 19 RETURN은 규격 및 케이블 검토가 끝나지 않아 각각 NC를 유지한다. DP20도 각각 NC다. 네이티브 DP를 대상으로 하며 DP++ 및 전원 의존 어댑터를 가정하지 않는다.
2. [HD3SS214](https://www.ti.com/lit/ds/symlink/hd3ss214.pdf) 표 7-1을 따라 AUX_SEL LOW를 유지했다. 응용 설명과의 차이, B 입력의 AUX 선택, 무전원 신호 허용과 격리는 제조사 확인과 측정이 필요하다. OE LOW의 소비전류를 무전원 누설로 해석하지 않는다.
3. [제조 조건](footprints.md)의 DPL 랜드, 마스크와 페이스트, 0201 실장, BGA, 안테나·케이스, 커넥터 공차와 부품 수급은 미승인이다. U6 뒤의 C7은 TP1과 다른 넷이다. 전원 재삽입, USB 열거·절전, 발열·리플을 확인한다.
4. 이 저장소에 제어 펌웨어는 없다. 양쪽 PC의 실제 제거와 복귀, 부팅·절전·Wi-Fi 부하, 4K60·HBR3, 시스템 ESD·EMC는 실물 미검증이다. 정전기 방전 후 잘못된 포트가 선택되거나 OFF가 풀리면 자동 복구해도 실패다.
