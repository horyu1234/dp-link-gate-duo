# Link Gate Duo 설계 문서

**LGD-DP2 · 2입력 1출력 DisplayPort 스위치 · D12 검토본 · 2026-12-26**

**[D12 변경 및 검증](duo/revision-d12.md)** · 모니터 쪽 AC 결합 커패시터, U1 접지 홀, 3313 적층을 적용했다. 근거는 [D11 종합 검토](duo/preflight-d11.md)에 있다. [D11 기록](duo/revision-d11.md)도 보존한다. 패널, 제조 파일과 발주 조건은 [발주 전 최종 검토](duo/order-d12.md)를 따른다.

이전 기록 · [D05 제작 전 재검토](duo/preflight-d05.md) · **[D04 제작 전 재검토 — 발주 보류](duo/preflight-d04.md)** · 무전원 HPD 정격과 포트 종단, 전원 및 제조 공정 검토가 남았다.

Link Gate Duo는 제품군 이름이다. 현재 DisplayPort 모델은 **LGD-DP2**, 보드 리비전은 **D12**다. **LGD-HD2**는 향후 HDMI 모델에 사용할 예정이며 이 설계와 검증 기록은 LGD-DP2에만 해당한다.

PC 두 대가 모니터 한 대를 공유한다. 선택하지 않은 PC에서는 모니터가 활성 디스플레이 목록에서 사라져야 한다. OFF는 두 PC에서 모두 모니터를 분리하는 명령이다. 기판 전원을 끄지 않고도 사용할 수 있어야 한다.

## Duo 설계 순서

| 순서 | 문서 | 다음 단계로 넘어가기 위한 조건 |
|---|---|---|
| 1 | [사용 시나리오와 상태 전환](duo/behavior.md) | 선택·분리·리셋 상태와 실패 시 동작 합의 |
| 2 | [회로 구성과 부품 검토](duo/architecture.md) | MUX 비활성 상태, HPD 독립 제어 필요성, 포트별 핀 대응 확인 |
| 3 | [시험 절차와 판정표](duo/validation.md) | 두 입력에서 실제 케이블 분리와 비교하고 링크 품질 기록 |

[D12 KiCad 프로젝트](../duo/link-gate-duo.kicad_pro)와 [전체 배선표](duo/wiring.md)를 먼저 확인한다. D12에서 J4와 TP1~TP9는 뒷면 관측 전용이고 전원은 J5로 공급한다. [후보 BOM](duo/bom.csv)은 126개 실장 위치와 뒷면 관측용 J4 및 TP1~TP9을 포함한다. [랜드와 제조 조건](duo/footprints.md)을 확인한다. [4층 PCB 배치·배선과 DRC 결과](duo/pcb.md)를 확인한다. 펌웨어는 없다. 아래 그림은 선택 경로의 개요이며 공통 HPD만 U2를 추가로 거친다. DP 1.4 HBR3 및 전원 제거 시 분리 동작은 미검증이다.

```text
PC 1 ──    IN 1 ── A ┐
                     ├─    U1   ─ C ── OUT ── Monitor
PC 2 ──    IN 2 ── B ┘      │
                        SEL / PD
                            │
  [1] [2] [OFF] ─────── ESP32-C3   ─────── LEDs
                            │
                      Wi-Fi (always on)
```

## 기존 1:1 보드를 참고할 때

루트 KiCad 프로젝트와 아래 자료는 **v1.1-dev**에 해당한다. 이 보드는 메인 링크를 직결하며 무전원에서 릴레이가 AUX와 HPD를 연결한다. Duo는 메인 링크도 선택하고 무전원에서는 두 입력 모두 분리를 목표로 한다.

- [HDMI 관찰과 DP 비교 시험](link-control.md) · [실물 시험 기준](bench-validation.md)
- [회로도 읽기](build/README.md) · [전체 배선](wiring.md) · [블록도](block-diagram.svg) · [부품표](parts/lcsc-selection.csv)
- [포트 매핑](dp-port-mapping.md) · [전력 예산](power-budget.md) · [검토 기록](schematic-review.md) · [변경 이력](revision-v1.1.md)
- [외곽](01-pcb-outline.md) · [적층](02-pcb-stackup.md) · [배치](03-pcb-placement.md) · [배선](04-pcb-routing.md) · [제작 전 검사](05-pcb-drc-checklist.md)

기존 문서의 경로는 검증 스크립트와 과거 기록에서 계속 참조한다. 해당 보드의 ERC·DRC 결과와 발주 조건은 Duo에 적용하지 않는다.
