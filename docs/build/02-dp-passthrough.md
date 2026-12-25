# 02 · DP Passthrough 시트 확인

> **1:1 v1.1-dev 참고 자료** · [Duo 2:1 설계 문서로 이동](../README.md)

원본: `sheets/dp_passthrough.kicad_sch`. J1/J2 두 부품의 Value는 `3VD51203-3D6A-7H`다. J1=GPU, J2=MONITOR 표기를 유지한다.

> 표준 DP 케이블 두 개에 맞춰 메인 링크를 교차했다. [수정·검증 기록](../revision-v1.1.md#open-hpd-fix)을 따른다.

| 핀 | 현재 연결 |
|---|---|
| 1/3, 4/6, 7/9, 10/12 | J1→J2: 1→12, 3→10, 4→9, 6→7, 7→6, 9→4, 10→3, 12→1 |
| 2/5/8/11/16 | 모두 GND |
| 13/14 | CONFIG1/CONFIG2 각각 J1↔J2 직결, GND와 별도 |
| 15/17 | J1은 AUX_GPU_P/N, J2는 AUX_MON_P/N |
| 18 | J1은 HPD_GPU, J2는 HPD_MON |
| 19 | J1.19↔J2.19, `Net-(J1-RETURN)`; GND와 별도 |
| 20 | J1/J2 각각 NC |
| 21~24 | 양쪽 SHELL, GND |

메인 링크는 4 lane/8개 신호선이다. 핀 1~12에는 GND 4개가 섞여 있으므로 “12 lane”으로 세지 않는다. 메인 링크 넷에는 커넥터 두 핀만 들어 있다.

AUX 계층 핀은 bidirectional, HPD_MON은 output, HPD_GPU는 input으로 실제 신호 방향에 맞췄다.

J1/J2 방향은 스위치·우회 분기와 HPD 신호 방향에 맞춰 구분한다. 메인 링크 수동 직결만으로 역방향에서 신호가 반드시 끊긴다고 단정하지 않는다.

다음: [AUX/HPD Switch](03-aux-hpd-switch.md).

2026-09-20 후속 PCB에서는 J1/J2 모두 Top(F.Cu), 서로 반대 가장자리를 향한다. 실장 면 변경과 핀 번호 매핑은 별개이며 위 교차를 유지한다. [케이블·커넥터 도면 대조](../dp-port-mapping.md)를 참조한다.
