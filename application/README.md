# 자기주도형 성리학 수양 교육 프로그램 (`application/`)

본 디렉터리는 경진신간 내각장판 《大學·中庸 附諺解》의 수양 철학을 일상에서 실천할 수 있도록 구현한 **웹 수양관(`web/`)**과 **터미널 CLI 코치(`seongri_cli/`)**를 포함합니다. 외부 패키지 설치 없이 표준 브라우저와 Python 3만으로 즉시 실행됩니다.

---

## 1. 웹 기반 수양관 (`application/web/`)

### 실행 방법
```bash
python -m http.server 8080 --directory application/web
```
실행 후 브라우저에서 `http://localhost:8080` 으로 접속하세요.

### 주요 기능
- **수양 대시보드**: 오늘의 경전 1구절, 6대 수양 역량(입지·거경·궁리·역행·성찰·수신) 실시간 SVG 레이더 차트, 누적 정좌 시간, 연속 성찰 일수(지성무식), JSON 데이터 내보내기/불러오기
- **원전 대조 학습관**: 영조대왕 어제, 《대학》 경1장·전10장, 《중용》 핵심 장구의 한문 원문·조선 언해·현대어 완역·주석 검색 및 필터링
- **6단계 수양 여정**: 단계별 핵심 강의, 확인 문답(퀴즈), 실천 체크리스트 완료 관리
- **거경 정좌 타이머**: 3/5/10/15분 정좌 타이머, 4-4-6 호흡 가이드, 수련 전후 정서 기록
- **궁리 5단계 탐구실**: 박학·심문·신사·명변·독행 5단계 윤리 딜레마 분석 노트
- **신독 일일 성찰록**: 매일 저녁 6대 영역 자가점검(1–5점)과 자겸(自慊)·일신(日新) 회고 기록

---

## 2. 터미널 CLI 수양 코치 (`application/seongri_cli/`)

### 주요 명령어
```bash
# 오늘의 경전 구절 (원문·언해·현대어·주석)
python application/seongri_cli/seongri_app.py quote

# 키워드로 원전 검색
python application/seongri_cli/seongri_app.py search 신독

# 6단계 교육과정 및 진도 확인
python application/seongri_cli/seongri_app.py curriculum

# 특정 단계 완료 처리
python application/seongri_cli/seongri_app.py complete ipji

# 거경 정좌 수련 기록 (분 단위)
python application/seongri_cli/seongri_app.py meditate --minutes 10 --mood "평온함"

# 궁리 5단계 윤리 탐구 기록
python application/seongri_cli/seongri_app.py inquire --title "팀 보고서 정직성" --bakhak "사실 확인" --simmun "이해관계자 영향" --sinsa "혈구지도 적용" --myeongbyeon "의리 우선" --dokhaeng "정확한 수치로 수정 제안"

# 신독 일일 성찰 기록
python application/seongri_cli/seongri_app.py reflect --ipji 4 --geogyeong 4 --gungri 5 --yeokhaeng 4 --seongchal 5 --susin 4 --jagyeom "약속 시간을 철저히 지킴" --ilsin "오후에 스마트폰 사용을 줄이기"

# 누적 수양 리포트 출력
python application/seongri_cli/seongri_app.py report
```
