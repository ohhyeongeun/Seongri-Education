# Seongri-Education (성리학적 인간 형성 수양 교육 프로젝트)

**경진신간 내각장판(1820) 《大學·中庸 附諺解》 원전 대조 현대 한국어 번역 · 학술논문 · 6단계 수양 교육과정 · 디지털 수양 교육 프로그램 · 교육효과 검증 연구 패키지**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Content: CC BY-SA 4.0](https://img.shields.io/badge/Docs-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE)
[![Live Demo](https://img.shields.io/badge/Live%20Web%20App-GitHub%20Pages-285e54.svg)](https://ohhyeongeun.github.io/Seongri-Education/)

> **웹 수양관 바로가기 (GitHub Pages)**: https://ohhyeongeun.github.io/Seongri-Education/

---

## 1. 프로젝트 개요

**Seongri-Education**은 조선시대 성리학(性理學)의 핵심 수양 경전인 **《대학(大學)》**과 **《중용(中庸)》**(경진신간 내각장판 《大學·中庸 附諺解》 대조)을 현대 한국어로 완역·주석하고, 그 사상적 핵심을 현대 교육공학 및 심리학의 언어로 재구성하여 **실천 가능한 디지털 수양 교육 프로그램**과 **학술논문·검증 도구**까지 통합 구축한 오픈소스 교육 연구 프로젝트입니다.

본 프로젝트는 단순한 고전 텍스트 디지털화를 넘어, 영조대왕 어제(英祖大王御製)에서 경계한 **“책은 책대로 있고 나는 나대로 있는(書自書, 我自我)”** 지식과 실천의 분리를 극복하고, 현대인이 일상 속에서 **입지(立志) → 거경(居敬) → 궁리(窮理) → 역행(力行) → 성찰(省察) → 수신(修身)**의 6단계 성리학적 인간 형성 과정을 체계적으로 훈련할 수 있도록 설계되었습니다.

---

## 2. 저장소 구조

| 디렉터리 | 내용 | 주요 산출물 |
|---|---|---|
| [`translation/`](translation/) | 원문 대조 한국어 번역 및 주석 | 서지 해제, 영조대왕 어제 완역, 독대학법·대학장구서, 《대학》 경1장·전10장 완역, 독중용법·중용장구서, 《중용》 1~33장 완역, 성리학 핵심 개념 사전 |
| [`paper/`](paper/) | 성리학적 인간 형성 학술논문 | 「성리학적 인간 형성을 위한 디지털 수양 교육 프로그램의 설계와 구현」 전문 (국·영문 초록, 이론, 원전분석, 설계, 연구설계, 참고문헌) |
| [`curriculum/`](curriculum/) | 6단계 수양 교육과정 및 교재 | 6주(42일) / 6일 집중과정 로드맵 및 단계별 교재(입지·거경·궁리·역행·성찰·수신) |
| [`application/`](application/) | 자기주도형 디지털 수양 프로그램 | **Interactive Web App** (원전 대조 열람, 6단계 여정, 거경 정좌 타이머, 궁리 5단계 워크시트, 신독 일일 성찰록, 6대 역량 레이더 차트) + **Python CLI 코치** + 단위 테스트 |
| [`research/`](research/) | 교육 효과 검증 방법 및 연구 도구 | 성리학적 수양 역량 척도(SCCS-30), 도덕적 판단력 사례 평가, 실험 프로토콜, 사전-사후 통계 분석 Python 파이프라인(`evaluation_analysis.py`) 및 합성 파일럿 데이터 |

---

## 3. 6단계 성리학 수양 교육 모델

| 단계 | 한자 | 핵심 경전 근거 | 현대적 교육 목표 |
|---|---|---|---|
| **1. 입지** | 立志 | 《대학》 명명덕·지선 / 《중용》 천명지위성 | 삶의 목적, 도덕적 정체성 및 핵심 가치관 확립 |
| **2. 거경** | 居敬 | 《대학》 정심·지정정안려득 / 《중용》 계신공구 | 주의 집중력, 정서 안정 및 내면의 경건한 마음가짐 훈련 |
| **3. 궁리** | 窮理 | 《대학》 격물치지(보망장) / 《중용》 박학·심문·신사·명변 | 사물의 이치 탐구, 비판적 사고 및 윤리적 분별력 함양 |
| **4. 역행** | 力行 | 《대학》 성의·혈구지도 / 《중용》 독행·오달도·삼달덕 | 도덕적 판단의 즉각적 일상 실천 및 타인 배려 구현 |
| **5. 성찰** | 省察 | 《대학》 일신우일신·자겸 / 《중용》 신독·반구저기 | 홀로 있을 때의 자기점검, 습관 교정 및 메타인지 성찰 |
| **6. 수신** | 修身 | 《대학》 수신제가치국평천하 / 《중용》 지성무식 | 지속적 인격 도야와 가정·공동체·사회로의 선한 영향력 확장 |

---

## 4. 빠른 실행 (Quick Start)

### 4.1 웹 기반 디지털 수양 프로그램 실행
별도 외부 패키지 설치 없이 Python 기본 내장 서버로 즉시 실행할 수 있습니다.

```bash
python -m http.server 8080 --directory application/web
```
브라우저에서 `http://localhost:8080` 에 접속하면 **원전 대조 학습관, 6단계 수양 여정, 거경 정좌 타이머, 궁리 5단계 노트, 신독 일일 성찰록, 6대 역량 대시보드**를 바로 사용할 수 있습니다.

### 4.2 터미널(CLI) 자기주도 수양 코치 실행
```bash
python application/seongri_cli/seongri_app.py --help
python application/seongri_cli/seongri_app.py quote
python application/seongri_cli/seongri_app.py curriculum
python application/seongri_cli/seongri_app.py reflect --stage geogyeong --score 4 --note "오전 업무 전 10분 정좌하며 마음을 가라앉힘"
python application/seongri_cli/seongri_app.py report
```

### 4.3 교육 효과 검증 통계 분석 실행
```bash
python research/evaluation_analysis.py --data research/pilot_synthetic_data.csv
```

### 4.4 전체 자동화 테스트 실행
```bash
python -m unittest discover -s tests -v
```

---

## 5. 원전 판본 및 저작권 안내

- 본 프로젝트의 번역 및 분석은 조선 순조 경진년(1820) 규장각 간행 **庚辰新刊 內閣藏板 《大學》·《中庸》** 계통의 공용 고전 텍스트(영조대왕 어제 1758, 주희 《大學章句》·《中庸章句》 1189, 명대 《四書大全》, 조선 선조 명찬 《四書諺解》)를 저본으로 대조하였습니다. 원문과 언해를 난외에 함께 실은 배치는 1820년 판본이 아니라 대조에 쓴 현대 영인본의 편집으로 보입니다([서지 해제](translation/00_bibliographic_note.md) 참고).
- **저작권 준수 원칙**: 현대 영인본 출판물(학민문화사, 2022)의 원본 스캔 이미지나 현대 편집자의 독자적 현토·방점 표 등은 본 공개 저장소에 일체 포함하지 않습니다. 퍼블릭 도메인 고전 원문과 본 프로젝트에서 새롭게 집필한 현대 한국어 번역·주석·논문·교육과정·소프트웨어 코드만 공개합니다.
- 소프트웨어 코드는 **MIT License**, 번역·논문·교재 문서는 **CC BY-SA 4.0** 라이선스로 공개됩니다.
