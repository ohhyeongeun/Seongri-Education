#!/usr/bin/env python3
"""Seongri-Education: Neo-Confucian Self-Cultivation CLI Coach.

Provides daily classical quotes from the 1820 Joseon Royal Edition of
Daxue and Zhongyong, 6-stage cultivation tracking, Geogyeong meditation
logging, 5-step Gungri ethical inquiry recording, and Sindok daily
reflection analytics.
"""

import argparse
from datetime import date
from pathlib import Path
import sys
from typing import List, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from storage import STAGE_KEYS, CultivationStore  # type: ignore
    from texts import PASSAGES, STAGE_MAP, STAGES, search_passages  # type: ignore
else:
    from .storage import STAGE_KEYS, CultivationStore
    from .texts import PASSAGES, STAGE_MAP, STAGES, search_passages

DEFAULT_DB_PATH = Path.home() / ".seongri_education" / "journal.json"


def _ensure_utf8_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="seongri-coach",
        description="성리학적 인간 형성을 위한 자기주도 수양 코치 (Seongri-Education CLI)",
    )
    parser.add_argument(
        "--store",
        type=Path,
        default=DEFAULT_DB_PATH,
        help="수양 기록 JSON 파일 경로 (기본값: ~/.seongri_education/journal.json)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_quote = sub.add_parser("quote", help="오늘의 경전 1구절(원문·언해·현대어·주석) 출력")
    p_quote.add_argument("--index", type=int, default=None, help="특정 구절 인덱스 지정")

    p_search = sub.add_parser("search", help="키워드로 《대학·중용》 원전 검색")
    p_search.add_argument("keyword", help="검색어 (예: 신독, 명덕, 혈구, 중화)")

    sub.add_parser("curriculum", help="6단계 수양 교육과정 및 완료 현황 표시")

    p_complete = sub.add_parser("complete", help="특정 수양 단계 완료 처리")
    p_complete.add_argument("stage", choices=STAGE_KEYS, help="완료할 단계 ID")

    p_med = sub.add_parser("meditate", help="거경(居敬) 정좌 수련 기록 저장")
    p_med.add_argument("--minutes", type=int, required=True, help="정좌 시간(분)")
    p_med.add_argument("--mood", default="고요하고 맑음", help="수련 후 마음 상태")
    p_med.add_argument("--note", default="", help="수련 소감")

    p_inq = sub.add_parser("inquire", help="궁리(窮理) 5단계 윤리 탐구 기록 저장")
    p_inq.add_argument("--title", required=True, help="딜레마/탐구 제목")
    p_inq.add_argument("--bakhak", required=True, help="1. 박학: 사실과 맥락")
    p_inq.add_argument("--simmun", required=True, help="2. 심문: 핵심 질문과 이해관계자")
    p_inq.add_argument("--sinsa", required=True, help="3. 신사: 편향 점검과 혈구지도")
    p_inq.add_argument("--myeongbyeon", required=True, help="4. 명변: 의리와 사욕 분별")
    p_inq.add_argument("--dokhaeng", required=True, help="5. 독행: 구체적 첫 실천")

    p_ref = sub.add_parser("reflect", help="신독(愼獨) 일일 성찰록 기록")
    for key in STAGE_KEYS:
        p_ref.add_argument(f"--{key}", type=int, default=4, help=f"{STAGE_MAP[key].name} 점수 (1~5)")
    p_ref.add_argument("--jagyeom", required=True, help="자겸(自慊): 오늘 떳떳했던 바른 실천")
    p_ref.add_argument("--ilsin", required=True, help="일신(日新): 내일 교정할 습관")

    sub.add_parser("report", help="누적 6대 수양 역량 및 활동 리포트 출력")
    return parser


def run_cli(argv: Optional[List[str]] = None) -> int:
    _ensure_utf8_stdout()
    parser = build_parser()
    args = parser.parse_args(argv)
    store = CultivationStore(args.store)

    if args.command == "quote":
        idx = args.index if args.index is not None else date.today().toordinal() % len(PASSAGES)
        p = PASSAGES[idx % len(PASSAGES)]
        print(f"[{p.chapter}] (연계 단계: {STAGE_MAP[p.stage].name})")
        print(f"원문  : {p.hanja}")
        print(f"언해  : {p.eonhae}")
        print(f"현대어: {p.modern}")
        print(f"주석  : {p.note}")
        return 0

    if args.command == "search":
        hits = search_passages(args.keyword)
        if not hits:
            print(f"'{args.keyword}'에 해당하는 원전 구절이 없습니다.")
            return 0
        print(f"검색 결과 {len(hits)}건:")
        for p in hits:
            print(f"- [{p.chapter}] {p.hanja}")
            print(f"  현대어: {p.modern}")
        return 0

    if args.command == "curriculum":
        completed = set(store.load()["completed_stages"])
        print("=== 성리학적 인간 형성 6단계 수양 과정 ===")
        for st in STAGES:
            mark = "완료" if st.id in completed else "진행 전"
            print(f"{st.order}. {st.name}({st.hanja}) [{st.id}] - {st.focus} ({mark})")
            print(f"   원전: {st.classic_ref}")
            print(f"   실천: {st.daily_practice}")
        return 0

    if args.command == "complete":
        store.mark_stage_complete(args.stage)
        st = STAGE_MAP[args.stage]
        print(f"{st.order}단계 {st.name}({st.hanja}) 과정을 완료로 기록했습니다.")
        return 0

    if args.command == "meditate":
        entry = store.add_meditation(args.minutes, args.mood, args.note)
        print(f"거경 정좌 {entry['minutes']}분 수련을 기록했습니다. ({entry['mood']})")
        return 0

    if args.command == "inquire":
        entry = store.add_inquiry(
            title=args.title,
            bakhak=args.bakhak,
            simmun=args.simmun,
            sinsa=args.sinsa,
            myeongbyeon=args.myeongbyeon,
            dokhaeng=args.dokhaeng,
        )
        print(f"궁리 5단계 탐구록 '{entry['title']}'을(를) 저장했습니다.")
        return 0

    if args.command == "reflect":
        scores = {k: getattr(args, k) for k in STAGE_KEYS}
        entry = store.add_reflection(scores=scores, jagyeom=args.jagyeom, ilsin=args.ilsin)
        print(f"신독 일일 성찰을 저장했습니다. (평균 {entry['average']:.2f} / 5.00)")
        return 0

    if args.command == "report":
        rep = store.summary_report()
        focus = STAGE_MAP[rep["recommended_focus"]]
        print("=== Seongri-Education 수양 리포트 ===")
        print(f"완료 단계      : {rep['completed_stages_count']} / 6")
        print(f"거경 정좌 누적 : {rep['meditation_total_minutes']}분 ({rep['meditation_sessions']}회)")
        print(f"궁리 탐구록    : {rep['inquiry_count']}건")
        print(f"신독 성찰 기록 : {rep['reflection_count']}일 (전체 평균 {rep['overall_average']:.2f}/5.00)")
        print("영역별 평균 점수:")
        for key in STAGE_KEYS:
            st = STAGE_MAP[key]
            print(f"  - {st.name}({st.hanja}): {rep['stage_averages'][key]:.2f}")
        print(f"다음 집중 추천 : {focus.name}({focus.hanja}) — {focus.focus}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(run_cli())
