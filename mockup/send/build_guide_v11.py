"""추가 기능(v1.1) 화면 흐름 안내 Word를 만든다. 화면 그림은 mockup/walkthrough_v11/ 의 것을 쓴다.

실행: python3 build_guide_v11.py
결과: 재고배분_화면흐름_안내_추가기능_v1.1.docx (이 폴더)
"""
import sys
import tempfile
from pathlib import Path

from docx.shared import Cm, Pt
from PIL import Image

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "deliverables" / "tobe"))
import build_docx_v2 as W  # noqa: E402

SHOTS = sorted((HERE.parent / "walkthrough_v11").glob("[0-9][0-9]_*.png"))
OUT = HERE / "재고배분_화면흐름_안내_추가기능_v1.1.docx"

FLOW = [
    ("1. 프로그램·파라미터 등록 (접속: 현업 사용자)", [
        ("P1 프로그램·파라미터", ["등록된 프로그램과 JSON에서 읽은 항목을 표시", "코드가 읽지 않는 항목은 '코드에서 사용 안 함'으로 표시"]),
        ("새 버전 등록", ["pipeline.py와 JSON 파일을 함께 등록. 설명 파일은 선택", "JSON의 새 항목(연휴 대비 결품 방지 일수)이 개발 없이 화면에 추가", "등록한 버전은 검증 실행과 IT혁신팀 승인을 거쳐 운영 버전이 됨 (기존 흐름과 동일)"]),
        ("반영 토글", ["끈 항목은 전달하지 않아 코드의 기본값 적용"]),
        ("템플릿", ["'연휴 전' 템플릿을 불러오면 바뀐 값을 표시", "현재 값을 새 이름의 템플릿으로 저장. 저장한 템플릿은 운영 실행과 예약에서 선택"]),
    ]),
    ("2. 운영 실행: 예약과 실행 전 확인 (접속: S&OP 담당자)", [
        ("R1 운영 실행", ["일정별로 템플릿을 지정해 예약. 겹치면 날짜 지정 일정이 우선", "자료 도착을 조건으로 하는 예약 가능"]),
        ("실행 전 확인", ["주요 파라미터의 운영값과 이번 실행 값을 비교", "리마인드: 연휴 전 기준 미달, 점·센터 배분 미실행", "해당 실행에 한해 값 변경 가능"]),
        ("실행 완료", ["확인 체크 후 실행", "업무 규칙 확인과 AI 검토까지 진행되고 검토 리스트 생성"]),
    ]),
    ("3. 검토 리스트와 질문 발송 (접속: S&OP 담당자)", [
        ("R2 검토 리스트", ["Rule과 AI가 제안한 확인 항목", "근거 수치, 질문 문안, 담당 MD 표시"]),
        ("질문 선택", ["보낼 질문을 체크박스로 선택", "담당자가 지정되지 않은 항목은 그 자리에서 지정"]),
        ("Teams 발송", ["담당자별로 묶어 발송", "담당 MD가 받는 메시지 내용 표시", "답변을 기다리지 않고 결과 승인 가능"]),
        ("답변 도착", ["Teams에서 한 답변이 목록에 기록", "답변은 배분에 자동 반영하지 않고 담당자가 확인"]),
    ]),
    ("4. ERP 전달 (접속: S&OP 담당자)", [
        ("R3 전달 전 재고 재확인", ["최신 재고와 비교해 정상, 수량 조정, 제외로 분류"]),
        ("전달과 반영 결과", ["현행 순서(온→오프, 양수도, 오프→온)대로 전달", "ELITE가 회신한 실패 건과 사유 표시"]),
        ("재전달", ["실패 건을 재확인 후 재전달하거나 제외"]),
    ]),
    ("5. 이력 조회 (접속: S&OP 담당자)", [
        ("미배분 사유 조회", ["과거 실행의 미배분 사유를 대화로 조회", "근거가 된 실행과 자료를 함께 표시"]),
        ("정책 변경 이력·효과 분석", ["파라미터 변경 일자와 사유 조회", "양수도 효과의 전후 비교 요약. 인과가 아님을 함께 표시"]),
    ]),
]
assert sum(len(s) for _, s in FLOW) == len(SHOTS) == 16


def crop_bottom(im):
    """화면 아래쪽의 빈 배경을 잘라낸다."""
    bg = im.getpixel((im.width - 5, im.height - 5))
    px = im.load()
    y = im.height - 1
    while y > 400 and all(px[x, y] == bg for x in range(int(im.width * 0.2), im.width, 16)):
        y -= 1
    return im.crop((0, 0, im.width, min(im.height, y + 48)))


def build():
    d = W.new_doc()
    W.footer(d, "재고배분 실행·검증 — 화면 흐름 안내 (추가 기능)")
    d.add_paragraph("화면 흐름 안내 — 추가 기능", style="Title").paragraph_format.space_after = Pt(16)
    W.kv(d, [
        ("목적", "To-Be 개발 방안 v1.1에서 추가된 기능의 화면 흐름을 순서대로 정리"),
        ("범위", "파라미터 동적 노출·토글·템플릿, 실행 전 확인·리마인드, 검토 리스트와 Teams 질문 발송, ERP 전달, 이력 조회. 그 밖의 추가 기능(SharePoint 연계, 리마인드 규칙 등록, 기준표, 지침 파일, 담당자 정보)은 개발 방안 5장 참고"),
        ("기존 자료", "등록, 검증 실행, 결과 확인, 운영 반영 승인 등 바뀌지 않은 흐름은 앞서 보낸 화면 흐름 안내와 영상 참고"),
        ("성격", "컨셉 예시 (화면의 수치와 이름은 실제 값이 아닌 예시)"),
        ("영상", "같은 순서를 담은 영상: 재고배분_추가기능_화면흐름_예시.mp4 (1분 53초)"),
    ], widths=(12, 88))
    d.add_page_break()
    W.h1(d, "화면 흐름").paragraph_format.space_before = Pt(0)
    tmp = Path(tempfile.mkdtemp()); n = 0
    for sec, steps in FLOW:
        W.h2(d, sec)
        for title, items in steps:
            p = d.add_paragraph()
            f = p.paragraph_format
            f.keep_with_next = True; f.space_before = Pt(12); f.space_after = Pt(4)
            f.left_indent = Cm(0.8); f.first_line_indent = Cm(-0.8); f.tab_stops.add_tab_stop(Cm(0.8))
            W.run(p, f"{n + 1}\t", 10.5, W.ACCENT, True)
            W.run(p, title, 10.5, W.INK, True)
            for x in items:
                b = d.add_paragraph(style="List Bullet")
                b.paragraph_format.keep_with_next = True; b.paragraph_format.left_indent = Cm(1.2)
                W.run(b, x, 9.5, W.SUB)
            im = crop_bottom(Image.open(SHOTS[n]).convert("RGB"))
            im = im.resize((1360, round(im.height * 1360 / im.width)), Image.LANCZOS)
            shot = tmp / f"{n + 1:02d}.jpg"; im.save(shot, quality=82)
            w = 14.4; h = w * im.height / im.width
            if h > 10.2:  # 한 쪽에 두 단계가 들어가도록 높이를 제한
                h = 10.2; w = h * im.width / im.height
            W.picture(d, shot, w, frame=True).paragraph_format.left_indent = Cm(0.8)
            n += 1
    d.save(OUT)
    return OUT


if __name__ == "__main__":
    print(build())
