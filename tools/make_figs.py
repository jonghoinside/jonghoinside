#!/usr/bin/env python3
"""프로필 README 그림 생성기. 사용: python3 make_figs.py <출력 폴더>
그림마다 밝은 화면용(-light)과 어두운 화면용(-dark) SVG를 만든다."""
import sys, os
from xml.sax.saxutils import escape

FONT = "system-ui,-apple-system,'Segoe UI','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif"
THEMES = {
    "light": dict(surface="#ffffff", border="#e7e7e7", ink="#191919", ink2="#666666",
                  grid="#e7e7e7", base="#c2c2c2", accent="#257de0", wash="#eaf3fe",
                  gray_fill="#f6f6f6", gray_line="#c2c2c2", band="#f9f9f9", on_accent="#ffffff"),
    "dark": dict(surface="#191919", border="#303030", ink="#efefef", ink2="#9c9c9c",
                 grid="#303030", base="#474747", accent="#338ced", wash="#16324f",
                 gray_fill="#232323", gray_line="#474747", band="#202020", on_accent="#ffffff"),
}
W = 880


def tw(s, fs):
    """글자 폭 어림 (한글 1em, 대문자·숫자 0.62em, 그 밖 0.55em)."""
    w = 0.0
    for ch in s:
        if ord(ch) > 0x2E80: w += 1.0
        elif ch == " ": w += 0.3
        elif ch in "·": w += 0.4
        elif ch.isupper() or ch.isdigit(): w += 0.62
        else: w += 0.55
    return w * fs


class Svg:
    bad = 0
    def __init__(self, h, t):
        self.h, self.t, self.o = h, t, []
        self.o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{h-1}" rx="12" fill="{t["surface"]}" stroke="{t["border"]}"/>')

    def text(self, x, y, s, fs=13, fill=None, weight=400, anchor="start", maxw=None):
        fill = fill or self.t["ink"]
        if maxw is not None and tw(s, fs) > maxw:
            print(f"넘침: {s!r} {tw(s, fs):.0f} > {maxw}", file=sys.stderr); Svg.bad += 1
        self.o.append(f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')

    def rect(self, x, y, w, h, fill, stroke=None, rx=8, sw=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}/>')

    def line(self, d, stroke=None, sw=1.5, marker=False):
        stroke = stroke or self.t["base"]
        m = ' marker-start="url(#a)" marker-end="url(#a)"' if marker else ""
        self.o.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{m}/>')

    def circle(self, x, y, r, fill, stroke=None, sw=0):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{st}/>')

    def out(self, title):
        t = self.t
        defs = (f'<defs><marker id="a" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="7" markerHeight="7">'
                f'<circle cx="4" cy="4" r="3" fill="{t["base"]}"/></marker></defs>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {self.h}" width="{W}" height="{self.h}" '
                f'font-family="{FONT}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{defs}'
                + "".join(self.o) + "</svg>\n")


# ---------------------------------------------------------------- 그림 0: 숫자
def fig_numbers(t):
    s = Svg(132, t)
    tiles = [("11개월", "오픈 → 양산 현장 상주", "대형 이커머스 물류센터"),
             ("2건", "최적화 운영 시스템 적용", "CP-SAT, 룰베이스와 병행 비교"),
             ("6종", "직접 구현한 연동 방식", "Socket·REST·DB·MQ·OPC·PLC"),
             ("30대", "AMR 동시 주행 모델", "실 WCS 규격으로 연동")]
    tw_, gap, x0 = 194, 16, 28
    for i, (v, l, n) in enumerate(tiles):
        x = x0 + i * (tw_ + gap)
        s.rect(x, 20, tw_, 92, t["band"], t["border"], rx=10)
        s.text(x + 16, 58, v, 28, weight=600, maxw=tw_ - 32)
        s.text(x + 16, 80, l, 13, weight=600, maxw=tw_ - 28)
        s.text(x + 16, 99, n, 12, t["ink2"], maxw=tw_ - 20)
    return s.out("핵심 숫자: 현장 상주 11개월, 최적화 운영 적용 2건, 연동 방식 6종, AMR 30대 모델")


# ---------------------------------------------------------------- 그림 A: 역할 지도
def fig_position(t):
    s = Svg(472, t)
    s.text(28, 38, "실물 설비 없이 운영 시스템을 검증하게 만드는 일", 17, weight=700)
    # 범례
    s.rect(28, 53, 12, 12, t["gray_fill"], t["gray_line"], rx=3)
    s.text(46, 64, "검증 대상인 실제 시스템", 12, t["ink2"])
    s.rect(196, 53, 12, 12, t["wash"], t["accent"], rx=3)
    s.text(214, 64, "직접 만들어 현장 설비와 사람의 자리를 대신하는 것", 12, t["ink2"])

    hub = (318, 165, 190, 150)            # x, y, w, h
    hx, hy, hw, hh = hub
    cy = hy + hh / 2                      # 240
    left = (28, 180, 200, 120)
    rx_, rw, rh = 652, 200, 88
    rys = [92, 196, 300]

    # 연결선 (상자보다 먼저 그려 상자 밑에 깔리게)
    s.line(f"M{left[0]+left[2]},{cy} H{hx}", marker=True)
    for off, ry in zip((-35, 0, 35), rys):
        yc = ry + rh / 2
        s.line(f"M{hx+hw},{cy+off} H530 V{yc} H{rx_}", marker=True)

    # 허브
    s.rect(hx, hy, hw, hh, t["gray_fill"], t["gray_line"], rx=10, sw=1.5)
    s.text(hx + hw / 2, cy - 22, "실 WCS · WES", 17, weight=700, anchor="middle", maxw=hw - 20)
    s.text(hx + hw / 2, cy + 2, "검증 대상", 13, weight=600, anchor="middle")
    s.text(hx + hw / 2, cy + 26, "운영 코드를 고치지 않고", 12, t["ink2"], anchor="middle", maxw=hw - 16)
    s.text(hx + hw / 2, cy + 43, "그대로 연결", 12, t["ink2"], anchor="middle")

    def mine(x, y, w, h, title, body, seat):
        s.rect(x, y, w, h, t["wash"], t["accent"], rx=10, sw=1.5)
        s.text(x + 14, y + 26, title, 14, weight=700, maxw=w - 28)
        yy = y + 46
        for b in body:
            s.text(x + 14, yy, b, 12, maxw=w - 24); yy += 17
        s.text(x + 14, y + h - 12, seat, 12, t["ink2"], maxw=w - 24)

    mine(*left, "상위 시스템 대역", ["MES REST Mock", "주문·배치 최적화 (CP-SAT)"], "WMS · MES 자리")
    mine(rx_, rys[0], rw, rh, "가상 PLC", ["Python · Melsec MC 3E"], "실제 PLC 자리")
    mine(rx_, rys[1], rw, rh, "설비 에뮬레이터", ["AutoMod · Plant Simulation"], "컨베이어·창고·AMR·로봇 자리")
    mine(rx_, rys[2], rw, rh, "가상 작업자", ["확률 모델 (삼각분포 · 회귀)"], "작업자 수십 명 자리")

    # 연결 방식 이름
    lab = lambda x, y, txt, mw: s.text(x, y, txt, 12, t["ink2"], anchor="middle", maxw=mw)
    lab((left[0] + left[2] + hx) / 2, cy - 9, "REST", 86)
    lab((left[0] + left[2] + hx) / 2, cy + 19, "DB to DB", 86)
    lab(591, rys[0] + rh / 2 - 8, "MC 3E Binary", 118)
    lab(580, rys[1] + rh / 2 - 8, "TCP Socket · DB", 118)
    lab(591, rys[2] + rh / 2 - 8, "HTTP/JSON · DB", 118)

    # 결과
    s.text(28, 420, "그래서 가능해지는 것", 13, weight=700)
    chips = ["설비 반입 전 통합 테스트", "에러 복구 시나리오 검증", "실 설비 없는 해외 FAT", "작업자 없이 오픈 전 물류 테스트"]
    x = 176
    for c in chips:
        w = tw(c, 12) + 24
        s.rect(x, 403, w, 26, t["band"], t["border"], rx=13)
        s.text(x + w / 2, 420, c, 12, anchor="middle")
        x += w + 8
    assert x - 8 <= W - 20, x
    s.text(28, 450, "같은 인터페이스로 움직이므로 WCS는 상대가 실물인지 가상인지 구분하지 못합니다.", 12, t["ink2"], maxw=W - 56)
    return s.out("역할 지도: 실 WCS·WES 주위의 상위 시스템, PLC, 설비, 작업자를 가상 대역으로 대신해 실물 설비 없이 검증")


# ---------------------------------------------------------------- 그림 B: 단계
def fig_lifecycle(t):
    s = Svg(348, t)
    s.text(28, 38, "프로젝트 어느 단계에 투입할 수 있나", 17, weight=700)
    s.text(28, 60, "설계 검토부터 운영 개선까지, 단계마다 실제로 한 일", 12, t["ink2"])
    stages = [
        ("설계 검토", ["물동량·설비 대수 분석", "레이아웃 · 주행 비교", "피킹 방식 선행연구"], "AMHS · AMR 30대 RDC"),
        ("개발", ["인터페이스 규격 저작", "에뮬레이터 · 가상 PLC", "CP-SAT 최적화 엔진"], "명령·이벤트·NG·ACK"),
        ("통합 테스트", ["WCS·WES 테스트베드", "에러 복구 시나리오", "해외 FAT 환경"], "완성차 · 이커머스 · 식품"),
        ("오픈 · 양산", ["현장 상주 11개월", "설계와 실제 차이 분석", "고객사 현장 비교 시험"], "대형 이커머스 물류센터"),
        ("운영 개선", ["최적화 운영 적용 2건", "지체 분석 · 재생 시각화", "서버 모니터링"], "룰베이스와 병행 비교"),
    ]
    x0, cw, gap, y0 = 28, 156, 11, 84
    for i, (name, items, ev) in enumerate(stages):
        x = x0 + i * (cw + gap)
        # 단계 머리
        s.rect(x, y0, cw, 34, t["accent"], rx=8)
        s.circle(x + 20, y0 + 17, 10, t["on_accent"])
        s.text(x + 20, y0 + 21.5, str(i + 1), 12, t["accent"], weight=700, anchor="middle")
        s.text(x + 38, y0 + 22, name, 14, t["on_accent"], weight=700, maxw=cw - 46)
        if i < len(stages) - 1:   # 다음 단계로
            ax = x + cw + gap / 2
            s.line(f"M{ax-3},{y0+12} L{ax+2},{y0+17} L{ax-3},{y0+22}", t["base"], 1.5)
        # 한 일
        s.rect(x, y0 + 42, cw, 136, t["band"], t["border"], rx=8)
        yy = y0 + 68
        for it in items:
            s.circle(x + 14, yy - 4, 2.5, t["accent"])
            s.text(x + 24, yy, it, 12, maxw=cw - 28); yy += 24
        s.line(f"M{x+12},{y0+134} H{x+cw-12}", t["grid"], 1)
        s.text(x + 12, y0 + 153, "근거", 11, t["ink2"], weight=600)
        s.text(x + 12, y0 + 169, ev, 12, t["ink2"], maxw=cw - 18)
    # 공통 띠
    y = y0 + 194
    s.rect(28, y, W - 56, 46, t["wash"], t["accent"], rx=8, sw=1.5)
    s.text(44, y + 19, "전 단계 공통 — AI 코딩 에이전트로 시뮬레이션 모델 개발·검증 자동화", 13, weight=700, maxw=W - 88)
    s.text(44, y + 37, "AutoMod · Plant Simulation: 레퍼런스 주입 + 컴파일 검증 루프 + 회귀 하네스", 12, t["ink2"], maxw=W - 88)
    return s.out("프로젝트 단계별 한 일: 설계 검토, 개발, 통합 테스트, 오픈·양산, 운영 개선")


# ---------------------------------------------------------------- 그림 C: 역량 근거
COLS = {  # 키: (머리 두 줄)
    "IF": ("인터페이스", "설계"), "SIM": ("시뮬레이션", "모델링"), "EMU": ("에뮬레이터", "가상 설비"),
    "DATA": ("데이터 분석", "시각화"), "FIELD": ("현장 대응", "통합 테스트"), "AI": ("AI 에이전트", "개발 자동화"),
    "OPT": ("최적화", ""), "MON": ("운영", "모니터링"),
}
FULL = {"IF": "인터페이스 설계", "SIM": "시뮬레이션 모델링", "EMU": "에뮬레이터 · 가상 설비", "DATA": "데이터 분석 · 시각화",
        "FIELD": "현장 대응 · 통합 테스트", "AI": "AI 에이전트 · 개발 자동화", "OPT": "최적화", "MON": "운영 모니터링"}
ROWS = [
    ("주요 프로젝트", None),
    ("반도체·디스플레이 AMHS 물동량 시뮬레이션", "SIM IF DATA"),
    ("완성차 공장 부품 물류 WCS 테스트베드", "SIM EMU IF FIELD"),
    ("물류센터 주문·배치 최적화 운영 적용 (2건)", "IF OPT FIELD DATA"),
    ("대형 이커머스 물류센터 오픈 → 양산 상주", "SIM EMU OPT FIELD DATA"),
    ("가상 PLC · 가상 작업자 에뮬레이터", "EMU IF FIELD DATA"),
    ("WCS ↔ 시뮬레이터 소켓 인터페이스 규격", "SIM IF DATA"),
    ("FMS 인수 시험(FAT) 환경", "EMU IF FIELD"),
    ("팔레트 피킹 조합 최적화 선행연구", "OPT DATA"),
    ("자율제조연구 TF — AI ↔ 운영 시스템 연동", "SIM IF AI"),
    ("2026 하반기", None),
    ("AMR 30대 RDC 시뮬레이션 · WCS 연동", "SIM EMU IF AI"),
    ("범용 가상 PLC 패키지", "EMU IF"),
    ("식품 물류센터 WCS 테스트베드", "SIM EMU IF FIELD"),
    ("작업 그래프 · 재생 시각화", "DATA"),
    ("AutoMod 개발 에이전트", "SIM AI"),
    ("Plant Simulation 에이전트", "SIM AI"),
    ("서버 모니터링", "IF MON"),
    ("서버 감시 AI Agent 인수인계 노트", "AI MON"),
]


def fig_matrix(t):
    counts = {k: sum(1 for _, m in ROWS if m and k in m.split()) for k in COLS}
    order = sorted(COLS, key=lambda k: -counts[k])          # 많이 한 것부터
    n_proj = sum(1 for _, m in ROWS if m)
    lx, colw = 28, 68
    gx = W - 28 - colw * len(order)                          # 격자 시작 x
    bar_top, bar_base = 96, 166                              # 막대 영역
    head_y = bar_base + 20
    row0 = head_y + 34
    rh = 25
    h = row0 + rh * len(ROWS) + 16
    s = Svg(h, t)
    s.text(28, 38, "역량별 근거 — 어떤 프로젝트에서 무엇을 했나", 17, weight=700)
    s.text(28, 60, f"점 하나는 그 프로젝트에서 실제로 맡은 일입니다. 막대는 프로젝트 {n_proj}건 중 해당 건수.", 12, t["ink2"])
    mx = max(counts.values())
    # 왼쪽 빈자리에 요지
    s.text(lx, 112, "가장 많이 맡은 일", 12, t["ink2"], weight=700)
    for r, k in enumerate(order[:3]):
        yy = 136 + r * 22
        s.circle(lx + 9, yy - 4.5, 9, t["accent"])
        s.text(lx + 9, yy, str(r + 1), 11.5, t["on_accent"], weight=700, anchor="middle")
        s.text(lx + 26, yy, FULL[k] + f"  {counts[k]}건", 13, weight=600, maxw=gx - lx - 40)
    s.line(f"M{gx},{bar_base} H{W-28}", t["base"], 1)
    for j, k in enumerate(order):
        cx = gx + colw * j + colw / 2
        bh = (bar_base - bar_top - 16) * counts[k] / mx
        # 위쪽만 둥근 막대
        x, y, w, r = cx - 11, bar_base - bh, 22, 4
        s.o.append(f'<path d="M{x},{bar_base} V{y+r} Q{x},{y} {x+r},{y} H{x+w-r} Q{x+w},{y} {x+w},{y+r} V{bar_base} Z" fill="{t["accent"]}"/>')
        s.text(cx, y - 6, str(counts[k]), 13, weight=600, anchor="middle")
        a, b = COLS[k]
        s.text(cx, head_y, a, 12, weight=600, anchor="middle", maxw=colw + 2)
        if b: s.text(cx, head_y + 15, b, 12, weight=600, anchor="middle", maxw=colw + 2)
    for i, (name, marks) in enumerate(ROWS):
        y = row0 + rh * i
        cyy = y + rh / 2
        if marks is None:
            s.rect(lx, y + 3, W - 56, rh - 5, t["band"], rx=5)
            s.text(lx + 10, cyy + 4.5, name, 12, t["ink2"], weight=700)
            continue
        s.line(f"M{lx},{y+rh} H{W-28}", t["grid"], 1)
        s.text(lx + 10, cyy + 4.5, name, 12.5, maxw=gx - lx - 14)
        ms = marks.split()
        for j, k in enumerate(order):
            cx = gx + colw * j + colw / 2
            if k in ms: s.circle(cx, cyy, 5.5, t["accent"])
            else: s.circle(cx, cyy, 1.5, t["base"])
    return s.out("역량별 근거 표: " + ", ".join(f"{FULL[k]} {counts[k]}건" for k in order))


FIGS = {"numbers": fig_numbers, "position": fig_position, "lifecycle": fig_lifecycle, "matrix": fig_matrix}

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for name, fn in FIGS.items():
        for mode, t in THEMES.items():
            p = os.path.join(out, f"{name}-{mode}.svg")
            open(p, "w", encoding="utf-8").write(fn(t))
    sys.exit(1 if Svg.bad else 0)
