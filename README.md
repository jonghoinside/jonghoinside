# 안종호 (Jongho An)

**물류자동화 시뮬레이션 분석 및 최적화 개발** — SFA S/W그룹 선임

물류 자동화 현장의 운영 시스템(WCS/WMS)과 **같은 인터페이스로 동작하는 검증용 에뮬레이터**를 만들고, **OR-Tools CP-SAT 최적화**를 개발해 운영 시스템에 연동하며, 오픈·양산 단계에는 **현장에 상주해 설계와 실제 거동의 차이를 찾아 조치**합니다. 2026년부터는 **AI 코딩 에이전트로 시뮬레이션 개발을 자동화**하고, 그 방식을 **운영 서버 모니터링**으로 넓히고 있습니다.

📧 jonghoinside@gmail.com · 최종 업데이트 2026-12

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
  <img src="assets/numbers-light.svg" width="100%" alt="핵심 숫자: 현장 상주 11개월, 최적화 운영 적용 2건, 연동 방식 6종, AMR 30대 모델">
</picture>

---

## 무엇을 하는 사람인가

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/position-dark.svg">
  <img src="assets/position-light.svg" width="100%" alt="실 WCS·WES 주위의 상위 시스템, PLC, 설비, 작업자를 가상 대역으로 대신해 실물 설비 없이 검증하는 구조">
</picture>

### 이런 일에 맞습니다

- **설비가 들어오기 전에 WCS·WES를 검증해야 하는 프로젝트** — 상대 시스템과 같은 인터페이스로 움직이는 에뮬레이터, 가상 PLC, 가상 작업자를 만들어 통합 테스트 환경을 세웁니다
- **인터페이스가 모호해 통합 테스트가 흔들리는 프로젝트** — 실제 시험 로그를 전수 분류해 명령·이벤트·NG·ACK 규격을 정의서로 확정합니다
- **오픈 뒤 처리량이 설계에 못 미치는 현장** — 상주하며 원인을 데이터로 찾고, 시뮬레이션과 CP-SAT 최적화로 개선안을 만들어 현장에서 비교합니다
- **사내 전용 언어·도구를 AI 에이전트가 다루게 해야 하는 팀** — 레퍼런스 주입, 컴파일 검증 루프, 회귀 하네스로 틀린 코드가 걸러지는 구조를 만듭니다

---

## 어느 단계에서 무엇을 했나

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lifecycle-dark.svg">
  <img src="assets/lifecycle-light.svg" width="100%" alt="프로젝트 단계별 한 일: 설계 검토, 개발, 통합 테스트, 오픈·양산, 운영 개선">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/matrix-dark.svg">
  <img src="assets/matrix-light.svg" width="100%" alt="프로젝트 17건과 역량 8가지의 대응표. 인터페이스 설계 11건, 시뮬레이션 모델링 9건, 에뮬레이터 7건 순">
</picture>

---

## 경력

| 기간 | 소속 | 역할 |
|---|---|---|
| 2021.08 ~ 현재 | **SFA S/W그룹** 선임 | 물류 시뮬레이션·에뮬레이션, 최적화, 인터페이스 설계, 현장 안정화. 팀 내 시뮬레이션 모델 전담 |
| 2025.10 ~ 2026.05 | 자율제조연구 TF (파견) | AI와 현장 운영 시스템을 잇는 인터페이스 설계, AI 학습용 시뮬레이션 테스트베드 구축 |
| 2021.03 ~ 2021.08 | ROS 자율 드론 개발자 과정 | Python·ROS 기반 자율비행 프로젝트 |
| 2019.10 ~ 2021.02 | 연구개발팀 | 반도체·디스플레이 AMHS(Stocker·OHT·AGV) 물동량 시뮬레이션·분석 |

산업경영공학 학사.

---

## 최근 프로젝트 (2026.07 ~ 12)

| 기간 | 프로젝트 | 한 일 |
|---|---|---|
| 2026.07 ~ 12 | **AMR 30대 RDC 시뮬레이션 · WCS 연동** | 음료 제조사 RDC의 AMR 30대와 설비(CSR·Layer·팔레트 매거진/디스펜서)를 AutoMod로 모델링하고 TCP 소켓 규격으로 WCS와 연동. 기존 파이썬 시뮬레이터의 dispatch 정책을 그대로 둔 채 같은 규격으로 명령을 내리는 Python WCS 서버를 구현. 같은 레이아웃을 Plant Simulation으로 병행 구축해 WCS 코드 수정 없이 연결하고, ACS 주행 방식(반응형 → 예약형 → 교통제어기)을 비교. 12월 새 레이아웃에서 두 모델 모두 전체 주문 완주 |
| 2026.07 ~ 12 | **범용 가상 PLC 패키지 (v1.1.0)** | 한 사이트 전용이던 Python 가상 PLC를 가상 PLC 서버 · 설정/메모리맵/인터페이스 편집기 · 2D 맵 모니터의 세 축으로 범용화. Melsec MC 3E Binary, 스캐너(STX/ETX), MV 설비(41바이트 프레임 + CRC16) 통신을 지원하고, 인터페이스 프로파일로 상대 시뮬레이터를 교체. DB 없이 뜨는 mock 모드, 테스트 300여 개, 신규 사이트 적용 가이드와 사용자 매뉴얼 작성 |
| 2026.11 | **식품 제조사 물류센터 WCS 테스트베드** | AutoMod 모델 · 경로 서버(Python TCP) · 실 WES · 실 WCS 네 프로그램을 묶고, 모델 기동 시 테스트 DB 초기화와 배치 투입까지 자동화. 운영자 화면 조작 타이밍에 따른 예외 시나리오 시험 |
| 2026.10 ~ 12 | **물류센터 작업 그래프 · 재생 시각화** | 에뮬레이터 테스트 런의 Oracle 이력을 스냅샷으로 고정하고 토트 이동·스테이션 체류·피킹을 추출해 간트 차트와 레이아웃 재생 화면(단일 HTML)으로 생성. 지체 분석(기준 시간으로 추림 → 문제 시점 찾기 → 재생)을 두 센터에 적용 |
| 2026.07 ~ 11 | **AutoMod 개발 에이전트** | 공개 자료가 거의 없는 AutoMod 언어를 AI 코딩 에이전트가 다루도록, 매뉴얼 레퍼런스 주입과 실제 빌더 컴파일 검증 루프를 구축. 린터·헤드리스 빌드·골든셋·회귀 하네스와 실수 사례집 100여 건 누적 |
| 2026.10 ~ 11 | **Plant Simulation 에이전트 · 학습** | Help 1만 1천여 쪽과 데모 모델 9종(구조·SimTalk)을 지식층으로 정리하고 COM 실행 하네스를 붙여, 실제 실행으로 검증한 내용만 확정하는 방식으로 구축. AutoMod 경험을 Plant Simulation으로 옮기는 6개월 커리큘럼 진행 중 |
| 2026.12 ~ | **서버 모니터링** | Windows·Linux·Oracle 수집 에이전트가 보낸 JSON을 메인 서버(FastAPI, SQLite)가 저장 → 감지 → 진단 → 텔레그램 알림. 정리한 문제 157개 중 150개 감지, 진단 절차 23개 구현, 운영 서버에 주는 부하 실측. 웹 화면 설계 중, LLM 연결 예정 |
| 2026.12 | **서버 감시 AI Agent 인수인계 노트** | 넘겨받은 서버 감시 AI Agent 코드를 수집 → 저장 → 판정 → 알림 흐름으로 따라가는 14단계 문서와 실습 스크립트로 정리 |

---

## 프로젝트 경험

- **완성차 공장 부품 물류 WCS 테스트베드** — 컨베이어·자동창고·GTP·피킹 로봇을 AutoMod 에뮬레이터로 구현하고 WCS DB와 다중 세션으로 명령·상태를 주고받는 인터페이스를 설계. 실물 설비 없이 상위 시스템 연동 통합 테스트와 에러 복구 시나리오 검증
- **물류센터 주문·배치 최적화 운영 적용 (2건)** — CP-SAT 최적화를 개발해 Flask REST·DB 연동으로 운영 WMS에 붙이고, 효과를 현장 실적과 운영 DB로 확인. 룰베이스와 병행 비교 운영
- **대형 이커머스 물류센터 오픈 → 양산 상주 (11개월)** — 층 단위 WCS 테스트베드로 통합 테스트 후 현장 상주. 예상 물동량 미달의 원인을 자동화 밖 피킹 동선에서 찾아 시뮬레이션과 CP-SAT 주문 배치로 개선안을 만들고 고객사와 현장 비교 테스트
- **가상 PLC · 가상 작업자 에뮬레이터** — 협력사 C# 시뮬레이터를 분석해 Python 가상 PLC(Melsec MC 3E)로 재구현하고 실 WCS와 3자 연동. 오픈 전 물류 테스트에 필요한 수십 명의 작업자를 확률 모델(삼각분포·SKU별 회귀) 기반 가상 작업자로 대체. 가상 작업자는 에뮬레이터 연동판(HTTP/JSON)과 현장 테스트용 자동 운전판(DB 폴링)을 병행 운용 → 가상 PLC는 2026년 하반기에 범용 패키지로 확장
- **WCS ↔ 시뮬레이터 소켓 인터페이스 규격 저작** — 실 WCS 시험 로그를 전수 분류해 명령·이벤트·NG·ACK 규격을 정의서로 동결하고, 완결 ACK 게이트로 실행 결정성을 확보한 뒤 정책 비교
- **FMS 인수 시험(FAT) 환경** — OPC UA 서버(Python) 동적 생성, MES REST Mock, DB 이관으로 실 설비 없이 해외 현지 FAT 지원
- **팔레트 피킹 조합 최적화 선행연구** — 1팔레트 → 2팔레트 조합 피킹 전환을 FIFO·GA·위치 순위 정렬·LP로 비교 분석 (단독 수행)
- **AutoMod 개발 자동화** — AI 코딩 에이전트 위에 AutoMod 언어 린터·헤드리스 빌드·골든셋·회귀 하네스를 구축해 시뮬레이션 모델 개발·검증을 자동화 → 위 "AutoMod 개발 에이전트"로 이어짐
- **반도체·디스플레이 AMHS 물동량 시뮬레이션** — Stocker·OHT·AGV 시스템의 설비 대수·처리량 분석, 강화학습 스케줄러 테스트용 소켓 연동 시뮬레이터

> 2025년 이후 코드는 AI 코딩 에이전트와 공동으로 작성했으며, 인터페이스 규약·판정 기준·완료 판단은 직접 했습니다.

---

## 기술 스택

| 분야 | 내용 |
|---|---|
| 시뮬레이션 | AutoMod (설비·물류 에뮬레이터, CAD → 모델 자동 생성), Plant Simulation (SimTalk, COM 자동화), AnyLogic |
| 최적화·분석 | OR-Tools CP-SAT, 선형회귀, GA · TSP 비교, pandas |
| 인터페이스 | Socket (길이 프리픽스 프레이밍), REST (Flask, FastAPI), RabbitMQ, DB to DB (폴링·프로시저), OPC UA, Melsec MC 3E |
| DB | Oracle, MSSQL, PostgreSQL, SQLite |
| 언어·프레임워크 | Python (asyncio, pytest, PyInstaller, tkinter/customtkinter), AutoMod 언어, SimTalk, C# (읽기·분석) |
| 모니터링·시각화 | 수집 에이전트(Windows·Linux·Oracle), 규칙 기반 감지·진단, 텔레그램 알림, 단일 HTML 간트·재생 화면 |
| 도구 | draw.io 인터페이스 정의서, Git / SVN, Linux 서버 배포, AI 코딩 에이전트 기반 개발 자동화 (레퍼런스 주입 · 컴파일 검증 루프 · 회귀 하네스) |

---

## 요즘 공부하는 것

- **Plant Simulation** — AutoMod로 만들던 모델을 SimTalk으로 처음부터 만들 수 있도록 6개월 커리큘럼 진행 중
- **로컬 LLM 에이전트** — 현장에 둘 수 있는 24GB GPU급 모델로 서버 모니터링을 돕는 구조(추론 엔진, RAG, 툴 호출·MCP, LangGraph). 정답이 정해진 판정은 규칙이 하고, 모르면 모른다고 보고하게 하는 것이 목표

---

## 저장소 안내

업무 저장소는 고객사 자료가 들어 있어 비공개입니다. 공개 저장소는 2021년 학습 기록입니다.

| 저장소 | 내용 |
|---|---|
| [LearningtheC](https://github.com/jonghoinside/LearningtheC) · [LearningtheCpp](https://github.com/jonghoinside/LearningtheCpp) · [C_practice](https://github.com/jonghoinside/C_practice) | C / C++ 학습 |
| [CodeUp](https://github.com/jonghoinside/CodeUp) | CodeUp 문제 풀이 |
| [Tetris_Game](https://github.com/jonghoinside/Tetris_Game) · [TextRPG_Game](https://github.com/jonghoinside/TextRPG_Game) · [RetroGames](https://github.com/jonghoinside/RetroGames) | 게임 만들기 연습 (테트리스, 텍스트 RPG, 레트로 게임) |
