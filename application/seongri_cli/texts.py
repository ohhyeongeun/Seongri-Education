"""Classical texts, 6-stage curriculum, and SCCS competency definitions."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class Passage:
    id: str
    book: str
    chapter: str
    stage: str
    hanja: str
    eonhae: str
    modern: str
    note: str


@dataclass(frozen=True)
class StageInfo:
    id: str
    order: int
    name: str
    hanja: str
    focus: str
    classic_ref: str
    daily_practice: str


STAGES: List[StageInfo] = [
    StageInfo(
        id="ipji",
        order=1,
        name="입지",
        hanja="立志",
        focus="삶의 목적과 가치관 확립",
        classic_ref="《대학》 경1장 명명덕·지선 / 〈영조대왕 어제〉",
        daily_practice="나의 입지문 낭독 및 오늘의 핵심 가치 1가지 실천",
    ),
    StageInfo(
        id="geogyeong",
        order=2,
        name="거경",
        hanja="居敬",
        focus="집중력과 마음가짐 훈련",
        classic_ref="《대학》 전7장 정심 / 《중용》 1장 계신공구",
        daily_practice="5~10분 정좌 호흡(4-4-6) 및 단일 작업 집중",
    ),
    StageInfo(
        id="gungri",
        order=3,
        name="궁리",
        hanja="窮理",
        focus="사물의 이치와 비판적 사고 탐구",
        classic_ref="《대학》 전5장 보망장 / 《중용》 6·20장 위학오목",
        daily_practice="박학·심문·신사·명변·독행 5단계로 일상 딜레마 분석",
    ),
    StageInfo(
        id="yeokhaeng",
        order=4,
        name="역행",
        hanja="力行",
        focus="도덕적 판단과 일상생활 실천",
        classic_ref="《대학》 전10장 혈구지도 / 《중용》 13·20장 충서",
        daily_practice="혈구지도 배려 1건 실천 및 언행일치 약속 이행",
    ),
    StageInfo(
        id="seongchal",
        order=5,
        name="성찰",
        hanja="省察",
        focus="자기반성과 행동 교정",
        classic_ref="《대학》 전2·6장 일신·신독 / 《중용》 14·33장 반구저기",
        daily_practice="매일 저녁 6대 영역 자가점검 및 자겸·일신 기록",
    ),
    StageInfo(
        id="susin",
        order=6,
        name="수신",
        hanja="修身",
        focus="지속적인 인격 수양과 공동체 확장",
        classic_ref="《대학》 수신제가치국평천하 / 《중용》 25–27장 지성무식",
        daily_practice="가정·직장·이웃으로 선한 영향력 확장 및 평생 수신 유지",
    ),
]

STAGE_MAP: Dict[str, StageInfo] = {s.id: s for s in STAGES}

PASSAGES: List[Passage] = [
    Passage(
        id="eoje-1",
        book="어제",
        chapter="영조대왕 어제 (1758)",
        stage="ipji",
        hanja="然是書與中庸相為表裏，次序條理若是瞭然，而學者其猶書自書、我自我，可勝歎哉！噫！明德在何？即在我一心。",
        eonhae="[내각장판 권두] 영조 34년 무인 10월 갑인일 명서",
        modern="이 《대학》은 《중용》과 서로 표리를 이루어 조리가 이토록 명료한데도, 배우는 자들이 오히려 책은 책대로 있고 나는 나대로 있으니 어찌 탄식을 이길 수 있겠는가! 명덕은 곧 나의 한마음에 있다.",
        note="지식과 실천이 분리되는 ‘서자서 아자아’를 경계하는 어제의 핵심 선언입니다.",
    ),
    Passage(
        id="dh-1",
        book="대학",
        chapter="《대학》 경1장 — 삼강령",
        stage="ipji",
        hanja="大學之道，在明明德，在親民，在止於至善。知止而后有定，定而后能靜，靜而后能安，安而后能慮，慮而后能得。",
        eonhae="大學의 道는 明德을 밝힘에 있으며 民을 새롭게 함에 있으며 지극한 善에 머무름에 있느니라.",
        modern="대학의 도리는 밝은 덕을 밝히는 데 있으며, 백성을 새롭게 하는 데 있으며, 지극한 선에 머무름에 있다.",
        note="명덕(虛靈不昧)을 회복하여 공동체를 새롭게 하는 성리학의 총강령입니다.",
    ),
    Passage(
        id="dh-5",
        book="대학",
        chapter="《대학》 전5장 — 격물치지 보망장",
        stage="gungri",
        hanja="所謂致知在格物者，言欲致吾之知，在即物而窮其理也。……至於用力之久，而一旦豁然貫通焉。",
        eonhae="이미 아는 이치로 말미암아 더욱 궁구하여 그 극치에 이르기를 구함이라.",
        modern="앎을 지극히 함이 격물에 있다는 것은 사물에 나아가 그 이치를 끝까지 궁구하는 데 있다. 오래 힘을 쓰면 어느 날 문득 활연관통하게 된다.",
        note="비판적 탐구와 인지적 통찰(궁리)의 원리를 밝힌 주희의 보망장입니다.",
    ),
    Passage(
        id="dh-6",
        book="대학",
        chapter="《대학》 전6장 — 성의와 신독",
        stage="seongchal",
        hanja="所謂誠其意者，毋自欺也。如惡惡臭，如好好色，此之謂自謙。故君子必慎其獨也。",
        eonhae="이른바 그 뜻을 정성되이 함은 스스로 속이지 말음이니 군자는 반드시 그 홀로 있음(獨)을 삼가느니라.",
        modern="뜻을 정성스럽게 한다는 것은 스스로를 속이지 않는 것이다. 그러므로 군자는 반드시 남이 보지 않는 홀로 있을 때를 삼간다(신독).",
        note="내재화된 자율적 자기통제력과 정직한 자기성찰(자겸)의 기준입니다.",
    ),
    Passage(
        id="dh-7",
        book="대학",
        chapter="《대학》 전7장 — 정심과 현존",
        stage="geogyeong",
        hanja="心不在焉，視而不見，聽而不聞，食而不知其味。此謂修身在正其心。",
        eonhae="마음이 여기 있지 아니하면 보아도 보이지 않고 들어도 들리지 않으며 먹어도 그 맛을 알지 못하느니라.",
        modern="마음이 지금 여기에 있지 않으면 보아도 보이지 않고, 들어도 들리지 않으며, 먹어도 그 맛을 알지 못한다.",
        note="감정 치우침을 다스리고 현재 순간에 깨어 있는 거경(집중) 훈련의 원전입니다.",
    ),
    Passage(
        id="dh-10",
        book="대학",
        chapter="《대학》 전10장 — 혈구지도",
        stage="yeokhaeng",
        hanja="所惡於上，毋以使下；所惡於下，毋以事上……此之謂絜矩之道。國不以利爲利，以義爲利也。",
        eonhae="윗사람에게서 싫어하는 바로써 아랫사람을 부리지 말며 아랫사람에게서 싫어하는 바로써 윗사람을 섬기지 말라.",
        modern="윗사람에게서 싫었던 바로 아랫사람을 부리지 말고, 아랫사람에게서 싫었던 바로 윗사람을 섬기지 말라. 나라는 이익이 아니라 의로움을 이익으로 삼는다.",
        note="공감적 공정성(혈구지도)과 윤리적 의사결정(이의로 이익 삼음)의 실천 원리입니다.",
    ),
    Passage(
        id="jy-1",
        book="중용",
        chapter="《중용》 제1장 — 천명·계신공구·중화",
        stage="geogyeong",
        hanja="天命之謂性，率性之謂道，修道之謂教。……喜怒哀樂之未發，謂之中；發而皆中節，謂之和。",
        eonhae="하늘이 명하신 것을 성이라 이르고 성을 따름을 도라 이르고 도를 닦음을 교라 이르느니라.",
        modern="하늘이 명하신 것을 본성이라 하고 본성을 따름을 도라 하며 도를 닦음을 교육이라 한다. 희로애락이 일어나기 전을 중, 일어나서 절도에 맞음을 화라 한다.",
        note="보편적 도덕 본성과 정서적 균형(중화)의 총강입니다.",
    ),
    Passage(
        id="jy-14",
        book="중용",
        chapter="《중용》 제14장 — 반구저기",
        stage="seongchal",
        hanja="射有似乎君子，失諸正鵠，反求諸其身。",
        eonhae="활쏘기가 군자와 같으니 과녁을 잃으면 돌이켜 그 몸에서 구하느니라.",
        modern="활쏘기는 군자와 같아서, 과녁을 빗맞히면 남을 탓하지 않고 돌이켜 자기 몸에서 원인을 찾는다.",
        note="외부 귀인을 멈추고 스스로 성장하는 성찰의 태도입니다.",
    ),
    Passage(
        id="jy-20",
        book="중용",
        chapter="《중용》 제20장 — 위학오목",
        stage="gungri",
        hanja="博學之，審問之，慎思之，明辨之，篤行之。果能此道矣，雖愚必明，雖柔必強。",
        eonhae="널리 배우고 자세히 물으며 신중히 생각하고 밝게 분별하여 독실히 행하라.",
        modern="널리 배우고, 자세히 묻고, 신중히 생각하고, 명백히 분별하며, 독실히 실천하라. 이 도를 능히 행하면 어리석은 이도 반드시 밝아지고 유약한 이도 반드시 강해진다.",
        note="탐구와 실천을 결합하는 5단계 성리학 학습법입니다.",
    ),
    Passage(
        id="jy-25",
        book="중용",
        chapter="《중용》 제25–26장 — 성기성물·지성무식",
        stage="susin",
        hanja="誠者非自成己而已也，所以成物也。故至誠無息。",
        eonhae="진실함은 자기만 이룰 뿐 아니라 만물을 이루는 까닭이라. 그러므로 지극한 정성은 쉼이 없느니라.",
        modern="진실함(성)은 자기 자신만 이루는 것이 아니라 타인과 만물까지 함께 이루는 것이다. 그러므로 지극한 정성은 쉼이 없다.",
        note="평생 수신이 공동체적 선(成物)으로 확장되는 원리입니다.",
    ),
]


def search_passages(keyword: str) -> List[Passage]:
    q = keyword.strip().lower()
    if not q:
        return list(PASSAGES)
    results = []
    for p in PASSAGES:
        blob = f"{p.book} {p.chapter} {p.stage} {p.hanja} {p.eonhae} {p.modern} {p.note}".lower()
        if q in blob:
            results.append(p)
    return results
