# LGD-DP2 D07 · U1 대체품 검토

2026-12-26 11:03 KST · [D07 회로와 미해결 항목](revision-d07.md) · [시험 목표](validation.md)

**D07에 그대로 실장할 수 있고 HBR3와 무전원 정격까지 확인된 단일 칩은 찾지 못했다.** 아래 TI 제품은 공개 PDF 본문과 주문 품번을 대조했다. JLCPCB 재고는 공개 상세 페이지의 조회값이며 10장에 각각 10개가 필요하다. 공정 손실분과 예약은 포함하지 않았다.

| 용도 | MPN | JLCPCB | 재고 | 제조사 전체 데이터시트 |
|---|---|---|---:|---|
| 단일 칩, HBR2 시험 후보 | TS3DV642A0RUAR | [C157482](https://jlcpcb.com/partdetail/C157482) | 16,467 | [SCDS343F](https://www.ti.com/lit/ds/symlink/ts3dv642.pdf) |
| 분리 구성, 메인 링크 | TMUXHS4412IRUAR | [C2977801](https://jlcpcb.com/partdetail/C2977801) | 2,819 | [SLASEW5A](https://www.ti.com/lit/ds/symlink/tmuxhs4412.pdf) |
| 분리 구성, AUX±와 HPD | TMUX1574PWR | [C2673443](https://jlcpcb.com/partdetail/C2673443) | 15,575 | [SCDS391C](https://www.ti.com/lit/ds/symlink/tmux1574.pdf) |

## 단일 칩으로 구성할 때

[TI 제품 사양](https://www.ti.com/product/TS3DV642)은 6Gbps다. DP 1.4 응용 예가 있지만 8.1Gbps/lane은 명시 범위를 넘는다. HBR2 5.4Gbps × 4 시험 후보이며 PC와 모니터가 HBR3를 협상하지 않도록 보장하는 기능은 없다.

[표 1, 16쪽](https://www.ti.com/lit/ds/symlink/ts3dv642.pdf#page=16)에 따라 2번 EN LOW는 전체 Hi-Z다. EN HIGH에서 16번 SEL1을 HIGH로 유지하면 17번 SEL2 LOW는 A, HIGH는 B다. SEL1 LOW에서는 D0만 연결된다. D07의 두 선택 입력을 묶은 구조를 재사용할 수 없다. **D07의 1번은 GND이고 이 부품의 1번은 VCC다.** 핀 수와 외형이 유사해도 PCB를 다시 설계해야 한다.

[7쪽 IOFF](https://www.ti.com/lit/ds/symlink/ts3dv642.pdf#page=7)는 양 포트 모두 VCC=0V, I/O 0~3.6V에서 ±10µA 한계다. 전원 상승·하강 중의 보장과 구분한다. [14쪽 및 17~18쪽](https://www.ti.com/lit/ds/symlink/ts3dv642.pdf#page=14)은 음전압 스윙을 허용하지 않고 DC 바이어스를 요구한다. TI 예시의 AC 결합과 AUX 종단을 외부 기기·케이블 두 개 조건에 맞춰 검토해야 한다.

## HBR3를 유지할 때

[TMUXHS4412 그림 7-9](https://www.ti.com/lit/ds/symlink/tmuxhs4412.pdf#page=17)는 4개 차동쌍을 전환하고 AUX·HPD를 외부에서 처리한다. [표 6-1](https://www.ti.com/lit/ds/symlink/tmuxhs4412.pdf#page=11)과 [TMUX1574 표 1](https://www.ti.com/lit/ds/symlink/tmux1574.pdf#page=24)을 조합하면 다음 제어가 가능하다. 공통 HPD의 U2는 독립 개방용으로 유지하는 안이다.

| PD 및 TMUX1574 EN | 공통 SEL | 동작 |
|---|---|---|
| HIGH | 무관 | 메인 링크 셧다운, AUX·HPD 스위치 Hi-Z |
| LOW | LOW | A 선택 |
| LOW | HIGH | B 선택 |

D07의 MUX_EN 기본 LOW를 그대로 적용하면 부팅 시 활성화된다. 비활성 기본값을 HIGH로 바꾸고 리셋 순서를 재검증해야 한다. [TMUX1574 6쪽](https://www.ti.com/lit/ds/symlink/tmux1574.pdf#page=6)은 VDD=0V, VS=0~3.6V, VD=0V일 때 IPOFF ±2µA를 명시한다. 역방향 조건을 이 수치로 단정하지 않는다.

**미해결 조건**은 [TMUXHS4412 5~6쪽](https://www.ti.com/lit/ds/symlink/tmuxhs4412.pdf#page=5)의 전원 조건이다. 3.3V 동작 시 공통모드 0~1.8V와 차동 1.8Vpp 한계, 양측 AC 결합 시 바이어스를 검토한다. PD=VCC에서 측정한 IHIZ 4µA는 VCC=0V에서의 IOFF를 보장하지 않는다. 외부 DP 기기가 켜진 채 보드가 꺼질 때의 단자 허용 전압과 역급전 한계를 TI에서 확인하기 전에는 제작을 승인하지 않는다.

[HD3SS214ZXHR](https://jlcpcb.com/partdetail/C3656515)와 [HD3SS214IZXHR](https://jlcpcb.com/partdetail/C3656533)는 각각 0개여서 제외했다. 이 검토 후 [D08](revision-d08.md)에서 분리 구성을 적용했다.
