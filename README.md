# 안종호 (Jongho An)

물류 자동화 현장에서 시뮬레이션과 에뮬레이터를 만드는 개발자입니다. SFA S/W그룹에서 일하고 있습니다.

설비가 들어오기 전에 운영 시스템(WCS·WES)을 미리 시험해 볼 수 있도록, 실제 설비와 같은 인터페이스로 움직이는 에뮬레이터·가상 PLC·가상 작업자를 만듭니다. 필요하면 OR-Tools CP-SAT로 주문·배치 최적화를 만들어 운영 시스템에 붙이고, 오픈 때는 현장에서 설계와 실제의 차이를 찾아 고칩니다. 요즘은 AI 코딩 에이전트로 시뮬레이션 모델 개발을 자동화하는 일과 서버 모니터링도 하고 있습니다.

📧 jonghoinside@gmail.com

---

## 하는 일

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/position-dark.svg">
  <img src="assets/position-light.svg" width="100%" alt="실 WCS·WES 주위의 상위 시스템, PLC, 설비, 작업자를 가상 대역으로 대신해 실물 설비 없이 시험하는 구조">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lifecycle-dark.svg">
  <img src="assets/lifecycle-light.svg" width="100%" alt="프로젝트 단계별로 하는 일: 설계 검토, 개발, 통합 테스트, 오픈·양산, 운영 개선">
</picture>

---

## 해 온 작업

- **WCS 테스트베드** — 컨베이어·자동창고·GTP·피킹 로봇·AMR을 AutoMod 에뮬레이터로 만들고 실 WCS·WES와 연결해, 설비 없이 통합 테스트와 에러 복구 시나리오를 확인
- **가상 PLC · 가상 작업자** — Melsec MC 3E로 WCS와 통신하는 Python 가상 PLC, 작업자의 작업 시간을 확률 모델로 대신하는 가상 작업자. 가상 PLC는 여러 사이트에 쓸 수 있는 패키지로 정리
- **인터페이스 규격** — WCS와 시뮬레이터 사이의 소켓 명령·이벤트·ACK 규격 작성, OPC UA 서버와 MES Mock으로 인수 시험(FAT) 환경 구성
- **주문·배치 최적화** — CP-SAT 최적화를 REST·DB 연동으로 운영 WMS에 적용, 팔레트 피킹 조합 선행연구
- **오픈 현장 지원** — 물류센터 오픈부터 양산까지 상주하며 물동량 문제의 원인을 찾고 개선안을 현장에서 비교
- **AMR 시뮬레이션** — AMR과 설비를 AutoMod와 Plant Simulation 두 가지로 모델링하고 WCS와 소켓으로 연동, 주행 제어 방식 비교
- **분석 · 시각화** — 테스트 런의 DB 이력에서 작업 간트 차트와 레이아웃 재생 화면을 만들어 지체 구간 분석
- **개발 에이전트** — AI 코딩 에이전트가 AutoMod·Plant Simulation을 다루도록 레퍼런스 주입, 컴파일 검증 루프, 회귀 하네스 구축
- **서버 모니터링** — Windows·Linux·Oracle 수집 에이전트와 메인 서버(수신 → 감지 → 진단 → 알림)
- **AMHS 물동량 시뮬레이션** — 반도체·디스플레이 Stocker·OHT·AGV 시스템의 설비 대수·처리량 분석

> 2025년 이후 코드는 AI 코딩 에이전트와 공동으로 작성했으며, 인터페이스 규약·판정 기준·완료 판단은 직접 했습니다.

---

## 기술 스택

| 분야 | 내용 |
|---|---|
| 시뮬레이션 | AutoMod, Plant Simulation (SimTalk), AnyLogic |
| 최적화·분석 | OR-Tools CP-SAT, 선형회귀, GA · TSP 비교, pandas |
| 인터페이스 | Socket, REST (Flask, FastAPI), RabbitMQ, DB to DB, OPC UA, Melsec MC 3E |
| DB | Oracle, MSSQL, PostgreSQL, SQLite |
| 언어 | Python (asyncio, pytest, tkinter), AutoMod 언어, SimTalk, C# (읽기·분석) |
| 도구 | Git / SVN, draw.io, Linux 서버 배포, AI 코딩 에이전트 |

---

## 이력

| 기간 | 소속 | 역할 |
|---|---|---|
| 2021.08 ~ 현재 | SFA S/W그룹 선임 | 물류 시뮬레이션·에뮬레이션, 최적화, 인터페이스 설계, 현장 안정화 |
| 2025.10 ~ 2026.05 | 자율제조연구 TF (파견) | AI와 현장 운영 시스템을 잇는 인터페이스 설계, 시뮬레이션 테스트베드 구축 |
| 2021.03 ~ 2021.08 | ROS 자율 드론 개발자 과정 | Python·ROS 기반 자율비행 프로젝트 |
| 2019.10 ~ 2021.02 | 연구개발팀 | 반도체·디스플레이 AMHS 물동량 시뮬레이션·분석 |

산업경영공학 학사.

---

## 요즘 공부하는 것

- **Plant Simulation** — AutoMod로 만들던 모델을 SimTalk으로 만들어 보는 중
- **로컬 LLM 에이전트** — 현장에 둘 수 있는 크기의 모델로 서버 모니터링을 돕는 구조 (추론 엔진, RAG, 툴 호출·MCP, LangGraph)

---

업무 저장소는 비공개입니다. 공개 저장소는 2021년 학습 기록입니다 — [LearningtheC](https://github.com/jonghoinside/LearningtheC) · [LearningtheCpp](https://github.com/jonghoinside/LearningtheCpp) · [C_practice](https://github.com/jonghoinside/C_practice) · [CodeUp](https://github.com/jonghoinside/CodeUp) · [Tetris_Game](https://github.com/jonghoinside/Tetris_Game) · [TextRPG_Game](https://github.com/jonghoinside/TextRPG_Game) · [RetroGames](https://github.com/jonghoinside/RetroGames)
