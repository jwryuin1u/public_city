"""To-Be 개발 방안 v1.1용 아키텍처 그림과 흐름도 2장. 추가 요구사항(ERP 자동 반영, Teams 발송, SharePoint, AI 검토·Agent, 검색)을 넣었다.

모양과 그리기 함수는 build_diagram_v2.py의 것을 쓴다.
실행: python3 build_diagram_v11.py
결과: 선제적양수도_ToBe_아키텍처_흐름도_v1.1.html (이 폴더). PNG는 이 HTML의 그림을 찍어 diagram_v11/ 에 둔다.
"""
from pathlib import Path

import build_diagram_v2 as G

HERE = Path(__file__).parent
OUT = HERE / "선제적양수도_ToBe_아키텍처_흐름도_v1.1.html"
card, arrow, label = G.card, G.arrow, G.label


def architecture():
    u = "1"
    W, H = 1280, 800
    s = [G.defs(u)]
    for x, y, w, h, name in [(16, 16, 232, 768, "고객 내부망 (기간계)"), (288, 16, 704, 768, "Azure"),
                             (1032, 16, 232, 288, "사용자"), (1032, 560, 232, 188, "Microsoft 365")]:
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" class="zone"/>')
        s.append(label(x + 16, y + 30, name, cls="zt"))

    # 고객 내부망
    s.append(card(32, 72, 200, 72, [("수집 중계 서버", "t"), ("Self-hosted Integration Runtime", "sv"), ("고객 내부망에 설치", "sub")]))
    s.append(label(32, 204, "원천 시스템", cls="cap"))
    s.append(card(32, 216, 200, 72, [("정보계", "t"), ("판매예측 (주 1회)", "sub"), ("코드표 5종", "sub")]))
    s.append(card(32, 296, 200, 56, [("LDX", "t"), ("공헌이익 (선택 입력)", "sub")], cls="card opt"))
    s.append(card(32, 360, 200, 56, [("ELITE", "t"), ("재고 (매일) · 배분 결과 반영", "sub")]))
    s.append(arrow("M132,216 V144", u))
    s.append(label(140, 184, "읽기 전용 조회"))
    s.append(arrow("M232,108 H312", u))
    s.append(label(32, 484, "ERP 자동 반영", cls="cap"))
    s.append(card(32, 496, 200, 72, [("IS팀 수신 프로그램", "t"), ("전달 구역에서 가져와 반영", "sub"), ("결과 회신", "sub")]))
    s.append(arrow("M132,496 V416", u))
    s.append(label(140, 460, "반영"))
    s.append(arrow("M312,532 H232", u, both=True))
    s.append(label(272, 522, "IS팀이 가져감", "middle"))
    s.append(label(272, 550, "결과 회신", "middle"))

    # Azure 1행
    s.append(card(312, 72, 208, 72, [("수집", "t"), ("Azure Data Factory", "sv"), ("기간계 데이터를 원본 그대로 수집", "sub")], num=1))
    s.append(card(536, 72, 208, 72, [("입력 구성", "t"), ("Azure Container Apps Job", "sv"), ("현행 파일 이름·형식으로 변환", "sub")], num=2))
    s.append(arrow("M520,108 H536", u))

    # 저장소
    s.append(card(312, 208, 656, 72, [("저장소", "t"), ("Azure Data Lake Storage Gen2", "sv"),
                                      ("수집 원본 · 입력 묶음 · 마스터 · 프로그램 · 결과 · ERP 전달 구역 · 이력", "sub")], num=3))
    s.append(arrow("M416,144 V208", u))
    s.append(label(424, 180, "수집 원본"))
    s.append(arrow("M640,144 V208", u))
    s.append(label(648, 172, "입력 묶음"))
    s.append(label(648, 188, "(현행 파일 형식)"))

    # 실행기와 AI
    s.append(card(312, 344, 208, 96, [("실행기 (검증용)", "t"), ("Azure Container Apps Job", "sv"), ("chip", "수정 없이 실행"),
                                      ("운영 결과 변경 불가 · 외부 차단", "sub")], num=4, cls="card hi"))
    s.append(card(536, 344, 208, 96, [("실행기 (운영용)", "t"), ("Azure Container Apps Job", "sv"), ("chip", "수정 없이 실행"),
                                      ("승인된 운영 버전만 실행", "sub")], num=4, cls="card hi"))
    s.append(card(760, 344, 208, 96, [("AI 검토 · Agent", "t"), ("Azure OpenAI (gpt-6-luna)", "sv"), ("검토 문장 작성", "sub"),
                                      ("이력 질의응답", "sub")], num=9))
    for cx in (416, 640):
        s.append(arrow(f"M{cx - 16},280 V344", u))
        s.append(label(cx - 24, 316, "입력 읽기", "end"))
        s.append(arrow(f"M{cx + 16},344 V280", u))
        s.append(label(cx + 24, 316, "결과 쓰기"))

    # 관리 화면
    s.append(card(312, 496, 656, 72, [("관리 화면", "t"), ("Azure App Service", "sv"),
                                      ("실행 · 파라미터 · 검토 리스트 · 질문 발송 · 승인 · ERP 전달 · 이력 조회", "sub")], num=5))
    s.append(arrow("M416,496 V440", u))
    s.append(label(424, 472, "검증 실행 시작"))
    s.append(arrow("M640,496 V440", u))
    s.append(label(648, 472, "운영 실행 시작"))
    s.append(arrow("M752,496 V280", u, both=True))
    s.append(label(762, 316, "업로드·조회"))
    s.append(arrow("M864,496 V440", u))
    s.append(label(872, 472, "검토·질의"))

    # 5행
    s.append(card(312, 632, 152, 88, [("기록 DB", "t"), ("Azure SQL Database", "sv"), ("버전 · 파라미터", "sub"), ("실행 이력 · 승인", "sub")], num=6))
    s.append(card(480, 632, 152, 88, [("로그인·권한", "t"), ("Microsoft Entra ID", "sv"), ("사내 계정 로그인", "sub"), ("역할 4종", "sub")], num=7))
    s.append(card(648, 632, 152, 88, [("검색", "t"), ("Azure AI Search", "sv"), ("사례 · 변경 사유", "sub"), ("지침 파일", "sub")], num=10))
    s.append(card(816, 632, 152, 88, [("알림 · 발송", "t"), ("Azure Logic Apps", "sv"), ("실패·완료 알림", "sub"), ("Teams 질문 발송", "sub")], num=8))
    s.append(arrow("M388,568 V632", u))
    s.append(label(396, 604, "기록"))
    s.append(arrow("M556,632 V568", u))
    s.append(label(564, 604, "인증"))
    s.append(arrow("M724,568 V632", u))
    s.append(label(732, 604, "검색"))
    s.append(arrow("M892,568 V632", u))
    s.append(label(900, 604, "발송 요청"))
    s.append('<rect x="312" y="736" width="656" height="32" rx="8" class="card"/>')
    s.append(label(324, 756.5, "공통", cls="t"))
    s.append(label(368, 756.5, "Key Vault · Container Registry · Log Analytics", cls="sv"))

    # 사용자
    for i, (role, what) in enumerate([("현업 사용자", "프로그램·JSON 등록 · 검증 실행"), ("S&OP 담당자", "실행 · 질문 선택 · 승인 · 기준 관리"),
                                      ("담당 MD", "질문 답변"), ("IT혁신팀", "운영 반영 승인")]):
        s.append(card(1048, 72 + i * 56, 200, 48, [(role, "t"), (what, "sub")]))
    s.append(arrow("M1032,160 H1020 Q1012,160 1012,168 V512 Q1012,520 1004,520 H968", u))
    s.append(label(1022, 428, "웹 접속"))
    s.append(label(1022, 444, "(사내 계정)"))

    # Microsoft 365
    s.append(card(1048, 604, 200, 56, [("SharePoint", "t"), ("현업 관리 데이터 업로드", "sub")]))
    s.append(card(1048, 676, 200, 56, [("Teams", "t"), ("질문 발송 · 답변 (담당 MD)", "sub")]))
    s.append(arrow("M1048,632 H1008 Q1000,632 1000,624 V556 Q1000,548 992,548 H968", u))
    s.append(arrow("M968,704 H1048", u))

    # 범례
    s.append('<rect x="776" y="80" width="16" height="16" rx="4" class="card hi"/>')
    s.append(label(800, 92, "pipeline.py가 실행되는 곳", cls="sub"))
    s.append('<rect x="776" y="106" width="16" height="12" rx="3" class="card opt"/>')
    s.append(label(800, 116, "선택 항목", cls="sub"))
    return W, H, "".join(s)


def flow_prod():
    u = "2"
    lanes = ["시스템 (자동)", "S&OP 담당자", "담당 MD", "IS팀 · ELITE"]
    steps = [
        (0, 1, [("데이터 수집 · 입력 검증", "t"), ("기간계 자동 수집 · SharePoint 반영", "sub")], "card"),
        (1, 2, [("실행 전 확인", "t"), ("템플릿 · 주요 파라미터 · 리마인드", "sub")], "card"),
        (0, 3, [("프로그램 실행", "t"), ("chip", "운영 버전 · 템플릿")], "card hi"),
        (0, 4, [("규칙 5개 확인 · AI 검토", "t"), ("Rule + LLM 검토 리스트 생성", "sub")], "card"),
        (1, 5, [("결과 확인 · 질문 선택", "t"), ("보낼 질문을 체크박스로 선택", "sub")], "card"),
        (1, 6, [("결과 승인", "t"), ("답변을 기다리지 않고 진행", "sub")], "card"),
        (0, 7, [("ERP 전달", "t"), ("재고 재확인 후 전달 구역에 생성", "sub")], "card"),
        (3, None, [("ELITE 반영", "t"), ("수신 프로그램이 가져가 반영 · 회신", "sub")], "card"),
        (1, 8, [("반영 결과 확인", "t"), ("실패 건은 재전달 또는 제외", "sub")], "card"),
    ]

    def extra(pad, head, bh, pitch, bw, lane_w, pos):
        x, y = pos[4]
        bx2 = pad + 2 * lane_w + 20
        out = [card(bx2, y, bw, bh, [("Teams로 확인 · 답변", "t"), ("답변은 이력과 사례에 기록", "sub")], cls="card opt")]
        out.append(arrow(f"M{x + bw},{y + bh / 2} H{bx2}", u, dashed=True))
        return "".join(out)

    return G.swimlane(u, lanes, steps, 272, (0, "예약 또는 담당자 요청"), extra)


def flow_test():
    u = "3"
    lanes = ["현업 사용자", "시스템 (자동)", "프로그램 작성자 · 담당 MD", "IT혁신팀"]
    steps = [
        (0, 1, [("pipeline.py · JSON 등록", "t"), ("화면에서 파일 업로드", "sub")], "card"),
        (1, None, [("문법 · 라이브러리 검사", "t"), ("버전 부여 · 파라미터 화면 구성", "sub")], "card"),
        (0, 2, [("조건 선택 후 검증 실행", "t"), ("버전 · 입력 일자 · 템플릿", "sub")], "card"),
        (1, None, [("검증용 실행기에서 실행", "t"), ("chip", "입력 검증 · 규칙 확인")], "card hi"),
        (0, 3, [("결과 확인", "t"), ("운영 버전 대비 차이 · 검토 리스트", "sub")], "card"),
        (0, 4, [("질문 선택 후 발송", "t"), ("Teams 또는 화면", "sub")], "card"),
        (2, None, [("답변 작성", "t"), ("정상 · 이동 제외 · 파라미터 · 로직 수정", "sub")], "card"),
        (1, 5, [("답변 반영 재테스트", "t"), ("chip", "해소 · 확인됨 · 남음")], "card hi"),
        (0, 6, [("운영 반영 요청", "t"), ("검토 항목 처리 상태 확인 후 요청", "sub")], "card"),
        (1, None, [("회귀 테스트 자동 수행", "t"), ("chip", "새 버전 · 운영 버전 비교")], "card hi"),
        (3, 7, [("검수 후 승인 또는 반려", "t"), ("비교 결과 확인", "sub")], "card"),
        (1, None, [("운영 버전 교체", "t"), ("다음 운영 실행부터 적용 · 되돌리기 가능", "sub")], "card"),
    ]

    def extra(pad, head, bh, pitch, bw, lane_w, pos):
        (x1, y1), (x2, y2) = pos[4], pos[8]
        lx = x1 - 10
        a, b = y1 + bh / 2, y2 + bh / 2
        out = [arrow(f"M{x1},{a} H{lx + 6} Q{lx},{a} {lx},{a + 6} V{b - 6} Q{lx},{b} {lx + 6},{b} H{x2}", u, dashed=True)]
        out.append(label(lx + 10, (a + b) / 2 + 28, "검토 항목 없음"))
        return "".join(out)

    return G.swimlane(u, lanes, steps, 272, (0, "프로그램을 수정했을 때"), extra)


def main():
    parts = [
        "<h1>선제적 양수도 프로세스 To-Be</h1>",
        "<h2>1. 아키텍처 (v1.1)</h2>",
        G.figure("fig-arch", architecture(),
                 "기간계 데이터를 수집해 Azure에서 pipeline.py를 실행하고, 결과를 AI로 검토해 담당 MD에게 Teams로 질문을 보내며, 승인된 결과는 IS팀 수신 프로그램이 가져가 ELITE에 반영하는 구성",
                 "v1.0 구성에 AI 검토·Agent(9), 검색(10), Teams 질문 발송, SharePoint 연계, ERP 자동 반영을 추가. "
                 "ERP 반영은 Azure에서 내부망으로 접속하지 않고 IS팀 수신 프로그램이 전달 구역에서 가져가는 방식"),
        "<h2>2. 운영 실행 흐름</h2>",
        G.figure("fig-prod", flow_prod(),
                 "운영 실행은 수집, 실행 전 확인, 프로그램 실행, AI 검토, 질문 선택과 Teams 발송, 결과 승인, ERP 전달, 반영 결과 확인 순서로 진행됨",
                 "담당 MD의 답변을 기다리지 않고 결과 승인과 ERP 전달을 진행. ELITE 반영은 IS팀 수신 프로그램이 수행하고 결과를 회신", "narrow"),
        "<h2>3. 검증 실행 흐름 (프로그램 수정 시)</h2>",
        G.figure("fig-test", flow_test(),
                 "검증 실행은 프로그램과 JSON 등록, 검증 실행, 결과 확인, 질문 발송과 답변, 재테스트, 운영 반영 요청, IT혁신팀 검수 순서로 진행됨",
                 "번호(1~7)는 To-Be 개발 방안 4장 '검증 실행 흐름'의 단계 번호. 답변 유형은 정상, 이동 제외, 파라미터 조정, 로직 수정 4종"),
    ]
    OUT.write_text("<!doctype html><html lang=ko><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
                   "<title>선제적 양수도 프로세스 To-Be</title><style>" + G.CSS + "</style></head><body><main>"
                   + "".join(parts) + "</main></body></html>", encoding="utf-8")
    print(OUT.name)


if __name__ == "__main__":
    main()
