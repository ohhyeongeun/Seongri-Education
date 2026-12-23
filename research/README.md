# 교육 효과 검증 연구 도구 및 자료 (`research/`)

본 디렉터리는 `Seongri-Education` 디지털 수양 교육 프로그램이 학습자의 **성리학적 수양 역량, 도덕적 판단력, 자기통제력**에 미치는 교육 효과를 실증적으로 검증하기 위한 측정 도구, 연구 프로토콜, 합성 파일럿 데이터셋 및 통계 분석 코드를 제공합니다.

## 구성 파일

| 파일 | 설명 |
|---|---|
| [`measurement_instruments.md`](measurement_instruments.md) | 6요인 30문항 성리학적 수양 역량 척도(SCCS-30), 도덕적 판단력 6대 딜레마 평가 루브릭, 6주 준실험 프로토콜 및 연구윤리(IRB) 지침 |
| [`evaluation_analysis.py`](evaluation_analysis.py) | 사전-사후-집단간 비교(Paired t-test, Cohen's d, 이중차분법 DID, 사전점수 보정 ANCOVA/OLS, Cronbach's α) 자동 산출 파이썬 스크립트 (외부 라이브러리 불필요) |
| [`pilot_synthetic_data.csv`](pilot_synthetic_data.csv) | 통계 분석 파이프라인 검증을 위한 합성 파일럿 데이터셋 ($N=60$: 실험집단 30명, 통제집단 30명) |

## 분석 스크립트 실행

```bash
# 합성 파일럿 데이터 생성 (재현 가능한 고정 시드)
python research/evaluation_analysis.py --generate-pilot research/pilot_synthetic_data.csv

# 교육 효과 검증 통계 리포트 산출
python research/evaluation_analysis.py --data research/pilot_synthetic_data.csv
```
