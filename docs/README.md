# DP Link Gate Duo 설계 문서

**2입력 1출력 DisplayPort 스위치 · 설계 검토 단계 · 2026-12-25**

PC 두 대가 모니터 한 대를 공유한다. 선택하지 않은 PC에서는 모니터가 활성 디스플레이 목록에서 사라져야 한다. OFF는 두 PC에서 모두 모니터를 분리하는 명령이다. 기판 전원을 끄지 않고도 사용할 수 있어야 한다.

## Duo 설계 순서

| 순서 | 문서 | 다음 단계로 넘어가기 위한 조건 |
|---|---|---|
| 1 | [사용 시나리오와 상태 전환](duo/behavior.md) | 선택·분리·리셋 상태와 실패 시 동작 합의 |
| 2 | [회로 구성과 부품 검토](duo/architecture.md) | MUX 비활성 상태, HPD 독립 제어 필요성, 포트별 핀 대응 확인 |
| 3 | [시험 절차와 판정표](duo/validation.md) | 두 입력에서 실제 케이블 분리와 비교하고 링크 품질 기록 |

현재 Duo 전용 회로도·PCB·BOM·펌웨어는 없다. 아래 그림의 블록과 제어선은 설계 후보이며, DP 1.4 HBR3 및 전원 제거 시 분리 동작은 미검증이다.

```text
PC 1 ── DP IN 1 ── A ┐
                     ├─ 2:1 MUX ─ C ── DP OUT ── Monitor
PC 2 ── DP IN 2 ── B ┘      │
                        SEL / OE
                            │
  [1] [2] [OFF] ─────── Controller ─────── LEDs
                            │
                      Wi-Fi (optional)
```

## 기존 1:1 보드를 참고할 때

루트 KiCad 프로젝트와 아래 자료는 **v1.1-dev**에 해당한다. 이 보드는 메인 링크를 직결하며 무전원에서 릴레이가 AUX와 HPD를 연결한다. Duo는 메인 링크도 선택하고 무전원에서는 두 입력 모두 분리를 목표로 한다.

- [HDMI 관찰과 DP 비교 시험](link-control.md) · [실물 시험 기준](bench-validation.md)
- [회로도 읽기](build/README.md) · [전체 배선](wiring.md) · [블록도](block-diagram.svg) · [부품표](parts/lcsc-selection.csv)
- [포트 매핑](dp-port-mapping.md) · [전력 예산](power-budget.md) · [검토 기록](schematic-review.md) · [변경 이력](revision-v1.1.md)
- [외곽](01-pcb-outline.md) · [적층](02-pcb-stackup.md) · [배치](03-pcb-placement.md) · [배선](04-pcb-routing.md) · [제작 전 검사](05-pcb-drc-checklist.md)

기존 문서의 경로는 검증 스크립트와 과거 기록에서 계속 참조한다. 해당 보드의 ERC·DRC 결과와 발주 조건은 Duo에 적용하지 않는다.
