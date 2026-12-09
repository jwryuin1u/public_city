"""아이콘이 들어간 아키텍처 그림 (PPT용 16:9). 내용은 build_diagram_v11.py의 아키텍처와 같다.

아이콘은 pip 패키지 'diagrams'에 들어 있는 Azure·Teams 아이콘 PNG를 쓴다 (pip install diagrams).
실행: python3 build_diagram_icons.py
결과: 선제적양수도_ToBe_아키텍처_아이콘_v1.1.html (이 폴더). PNG는 이 HTML을 찍어 diagram_v11/ 에 둔다.
"""
import base64
import math
import os
from html import escape as e
from pathlib import Path

import diagrams

HERE = Path(__file__).parent
OUT = HERE / "선제적양수도_ToBe_아키텍처_아이콘_v1.1.html"
RES = Path(os.path.dirname(diagrams.__file__)).parent / "resources"
W, H = 1600, 900
R = 36  # 화살표가 아이콘에서 떨어지는 거리

ICON = {
    "adf": "azure/integration/data-factories.png", "aca": "azure/compute/container-apps.png",
    "adls": "azure/storage/data-lake-storage.png", "app": "azure/web/app-services.png",
    "sql": "azure/databases/sql-database.png", "logic": "azure/integration/logic-apps.png",
    "kv": "azure/security/key-vaults.png", "acr": "azure/containers/container-registries.png",
    "la": "azure/monitor/log-analytics-workspaces.png", "aoai": "azure/aimachinelearning/azure-openai.png",
    "search": "azure/web/cognitive-search.png", "entra": "azure/identity/azure-active-directory.png",
    "storage": "azure/storage/storage-accounts.png", "teams": "saas/chat/teams.png",
    "server": "onprem/compute/server.png", "db": "generic/database/sql.png", "users": "onprem/client/users.png",
}


def uri(key):
    return "data:image/png;base64," + base64.b64encode((RES / ICON[key]).read_bytes()).decode()


def node(cx, cy, icon, title, sub=(), size=52, hi=False):
    out = []
    if hi:
        out.append(f'<rect x="{cx - 42}" y="{cy - 38}" width="84" height="76" rx="12" class="hi"/>')
    if icon == "sharepoint":  # 아이콘 세트에 없어 중립적인 문서함 모양으로 그린다
        out.append(f'<rect x="{cx - 22}" y="{cy - 24}" width="44" height="48" rx="6" class="doc"/>'
                   + "".join(f'<path d="M{cx - 12},{cy - 10 + i * 10} H{cx + 12}" class="docl"/>' for i in range(3)))
    else:
        out.append(f'<image href="{uri(icon)}" x="{cx - size / 2}" y="{cy - size / 2}" width="{size}" height="{size}"/>')
    y = cy + size / 2 + (26 if hi else 18)
    out.append(f'<text x="{cx}" y="{y}" text-anchor="middle" class="t">{e(title)}</text>')
    for i, s in enumerate(sub):
        out.append(f'<text x="{cx}" y="{y + 16 + i * 14}" text-anchor="middle" class="sub">{e(s)}</text>')
    return "".join(out)


def line(a, b, label=None, dashed=False, both=False, dy=-6, ra=None, rb=None):
    """아이콘 아래에는 이름이 있으므로, 아래쪽으로 드나드는 선은 이름을 지나지 않게 더 멀리서 끊는다."""
    (x1, y1), (x2, y2) = a, b
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    ra = ra or (84 if uy > 0.3 else 44)
    rb = rb or (84 if uy < -0.3 else 44)
    sx, sy, ex, ey = x1 + ux * ra, y1 + uy * ra, x2 - ux * rb, y2 - uy * rb
    out = (f'<path d="M{sx:.1f},{sy:.1f} L{ex:.1f},{ey:.1f}" class="{"ln dash" if dashed else "ln"}" marker-end="url(#ar)"'
           + (' marker-start="url(#ar)"' if both else "") + "/>")
    if label:
        out += f'<text x="{(sx + ex) / 2:.1f}" y="{(sy + ey) / 2 + dy:.1f}" text-anchor="middle" class="lb">{e(label)}</text>'
    return out


def path(d, label=None, lx=0, ly=0, dashed=False, anchor="start"):
    out = f'<path d="{d}" class="{"ln dash" if dashed else "ln"}" marker-end="url(#ar)"/>'
    if label:
        out += f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" class="lb">{e(label)}</text>'
    return out


def zone(x, y, w, h, name):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" class="zone"/><text x="{x + 18}" y="{y + 32}" class="zt">{e(name)}</text>'


def build():
    s = ['<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M1,1.5 L9,5 L1,8.5" class="ah"/></marker></defs>']
    s += [zone(20, 20, 280, 860, "고객 내부망 (기간계)"), zone(330, 20, 850, 860, "Azure"),
          zone(1240, 20, 340, 300, "사용자"), zone(1240, 370, 340, 340, "Microsoft 365")]

    # 좌표
    SHIR, INFO, LDX, ELITE, ISP = (160, 130), (80, 340), (240, 340), (160, 540), (160, 740)
    ADF, PREP, ADLS = (440, 130), (620, 130), (800, 130)
    RUN_T, RUN_P, SEARCH, AOAI = (440, 330), (620, 330), (960, 330), (1090, 330)
    SQL, APP, DROP, ENTRA, LOGIC = (620, 530), (800, 530), (440, 740), (800, 740), (1090, 720)
    USERS, SP, TEAMS = (1410, 120), (1410, 480), (1410, 620)

    # 연결선 (아이콘보다 먼저 그려 아이콘 아래에 둔다)
    s += [line(INFO, SHIR), line(LDX, SHIR, dashed=True), line(ELITE, SHIR, "읽기 전용 조회", dy=40),
          line(SHIR, ADF, "수집"), line(ADF, PREP), line(PREP, ADLS, "입력 묶음"),
          line(ADLS, RUN_T, both=True), line(ADLS, RUN_P, "입력 읽기 · 결과 쓰기", both=True, dy=-10),
          line(APP, RUN_T, rb=104), line(APP, RUN_P, "실행 시작", dy=16, rb=104),
          line(APP, ADLS, "업로드 · 조회", both=True, dy=4),
          line(APP, SQL, "기록"), line(APP, SEARCH, "검색"), line(APP, AOAI, "검토 · 질의", dy=18),
          line(ENTRA, APP, "인증"), line(APP, LOGIC, "발송 요청", dy=-8),
          line(APP, DROP, "전달 데이터", dy=-8), line(DROP, ISP, "IS팀이 가져감", both=True, dy=-10), line(ISP, ELITE, "반영")]
    s.append(path("M1240,150 H1195 V505 H840", "웹 접속 (사내 계정)", 1188, 250, anchor="end"))
    s.append(path("M1374,480 H1215 V545 H840", "현업 관리 데이터", 1368, 472, anchor="end"))
    s.append(path("M1126,720 H1300 V620 H1374", "질문 발송 · 답변", 1136, 712))

    # 아이콘
    s += [node(*SHIR, "server", "수집 중계 서버", ("Self-hosted Integration Runtime",)),
          node(*INFO, "db", "정보계", ("판매예측, 코드표",)), node(*LDX, "db", "LDX", ("공헌이익 (선택)",)),
          node(*ELITE, "db", "ELITE (ERP)", ("재고, 배분 결과 반영",)),
          node(*ISP, "server", "IS팀 수신 프로그램", ("ELITE 반영 · 결과 회신",)),
          node(*ADF, "adf", "수집", ("Azure Data Factory",)), node(*PREP, "aca", "입력 구성", ("Container Apps Job",)),
          node(*ADLS, "adls", "저장소", ("Data Lake Storage Gen2",)),
          node(*RUN_T, "aca", "실행기 (검증용)", ("Container Apps Job", "pipeline.py 실행"), hi=True),
          node(*RUN_P, "aca", "실행기 (운영용)", ("Container Apps Job", "pipeline.py 실행"), hi=True),
          node(*SEARCH, "search", "검색", ("Azure AI Search",)), node(*AOAI, "aoai", "AI 검토 · Agent", ("Azure OpenAI", "gpt-6-luna")),
          node(*SQL, "sql", "기록 DB", ("Azure SQL Database",)), node(*APP, "app", "관리 화면", ("Azure App Service",)),
          node(*DROP, "storage", "ERP 전달 구역", ("저장소 안의 별도 구역",)), node(*ENTRA, "entra", "로그인 · 권한", ("Microsoft Entra ID",)),
          node(*LOGIC, "logic", "알림 · 발송", ("Azure Logic Apps",)),
          node(*USERS, "users", "사용자 4종", ("현업 사용자 · S&OP 담당자", "담당 MD · IT혁신팀")),
          node(*SP, "sharepoint", "SharePoint", ("양수도 그룹 등 업로드",)), node(*TEAMS, "teams", "Teams", ("담당 MD에게 질문 · 답변",))]
    # 공통 리소스 (작게)
    s.append('<text x="900" y="72" class="sub">공통</text>')
    for x, k, n in [(940, "kv", "Key Vault"), (1030, "acr", "Container Registry"), (1120, "la", "Log Analytics")]:
        s.append(f'<image href="{uri(k)}" x="{x - 17}" y="88" width="34" height="34"/><text x="{x}" y="140" text-anchor="middle" class="sub">{n}</text>')
    # 범례
    s.append(zone(1240, 760, 340, 120, "범례"))
    s.append('<rect x="1262" y="812" width="22" height="18" rx="5" class="hi"/><text x="1294" y="826" class="sub">pipeline.py를 실행하는 곳</text>')
    s.append('<path d="M1262,852 H1284" class="ln dash"/><text x="1294" y="856" class="sub">선택 항목</text>')
    return "".join(s)


CSS = """
body{margin:0;background:#fff;font-family:'Pretendard','Noto Sans KR','Malgun Gothic','Apple SD Gothic Neo','NanumGothic',sans-serif}
svg{display:block;width:100%;height:auto}
.zone{fill:#f6f6f6}.zt{font-size:15px;font-weight:600;fill:#171717}
.t{font-size:13px;font-weight:600;fill:#171717}.sub{font-size:11px;fill:#666}
.lb{font-size:11px;fill:#444;paint-order:stroke;stroke:#f6f6f6;stroke-width:4px;stroke-linejoin:round}
.ln{fill:none;stroke:#525252;stroke-width:1.3}.ln.dash{stroke-dasharray:5 4;stroke:#737373}
.ah{fill:none;stroke:#525252;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.hi{fill:#e7f1f0;stroke:#0f5c5c;stroke-width:1.3}
.doc{fill:#fff;stroke:#737373;stroke-width:1.5}.docl{stroke:#737373;stroke-width:1.5}
"""


def main():
    OUT.write_text("<!doctype html><html lang=ko><head><meta charset=utf-8><title>선제적 양수도 프로세스 To-Be 아키텍처</title><style>" + CSS
                   + f'</style></head><body><svg id="arch" viewBox="0 0 {W} {H}" role="img" aria-label="선제적 양수도 프로세스 To-Be 아키텍처">'
                   + f'<rect width="{W}" height="{H}" fill="#fff"/>' + build() + "</svg></body></html>", encoding="utf-8")
    print(OUT.name)


if __name__ == "__main__":
    main()
