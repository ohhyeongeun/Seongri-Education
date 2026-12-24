# 성리학적 인간 형성을 위한 디지털 수양 교육 프로그램의 설계와 구현
## — 경진신간 내각장판 《대학·중용 부언해》의 원전 분석을 중심으로 —

**Design and Implementation of a Digital Self-Cultivation Educational Program for Neo-Confucian Character Formation: Based on Textual Analysis of the 1820 Joseon Royal Edition of *Daxue* and *Zhongyong***

---

## 국문 초록

본 연구는 디지털 전환과 알고리즘 기반 주의력 분산이 심화되는 현대 사회에서 인성교육이 직면한 ‘지식과 실천의 괴리(Knowing-Doing Gap)’를 극복하기 위하여, 조선 성리학의 핵심 수양 경전인 경진신간 내각장판(1820) 《대학·중용 부언해(大學·中庸 附諺解)》를 원전 분석하고, 이를 토대로 현대적 디지털 수양 교육 프로그램(`Seongri-Education`)을 설계·구현하며, 그 교육적 효과를 검증하기 위한 연구 설계를 제시하는 데 목적이 있다.

원전 분석 결과, 영조대왕 어제(1758)가 진단한 “책은 책대로 있고 나는 나대로 있는(書自書, 我自我)” 병폐는 오늘날의 인지 편중형 윤리교육이 지닌 한계와 본질적으로 동일하며, 《대학》의 삼강령·팔조목과 《중용》의 인심·도심설, 중화론, 위학오목(博學·審問·愼思·明辨·篤行)은 서로 표리(表裏)를 이루어 도덕적 판단력과 자기통제력을 통합적으로 기르는 체계적 수양 원리를 제공함을 확인하였다. 이를 교육공학적으로 재해석하여 **입지(立志) → 거경(居敬) → 궁리(窮理) → 역행(力行) → 성찰(省察) → 수신(修身)**의 6단계 순환 수양 교육 모델을 도출하고, 웹 기반 학습 환경과 파이썬 CLI 기반 일일 성찰 엔진을 결합한 오픈소스 디지털 수양 프로그램을 구현하였다. 나아가 6주 준실험 사전-사후-추후 통제집단 설계와 30문항 성리학적 수양 역량 척도(SCCS-30), 도덕적 판단력 검사(K-DIT), 간이 자기통제력 척도(BSCS)를 연계한 혼합연구 검증 프로토콜 및 자동화된 통계 분석 파이프라인을 구축하였다. 본 연구는 전통 동양 인성 철학을 실행 가능한 오픈소스 교육 소프트웨어와 실증 연구 틀로 통합하였다는 점에서 인성교육학 및 교육공학 분야에 이론적·실천적 의의를 지닌다.

**주제어**: 성리학, 대학(大學), 중용(中庸), 경진신간 내각장판, 디지털 수양 교육, 도덕적 판단력, 자기통제력, 인성교육 설계

---

## Abstract

In an era characterized by digital hyper-connectivity and algorithmic distraction, contemporary character education frequently suffers from a persistent knowing–doing gap. This study investigates the 1820 Joseon royal edition of the *Great Learning* and the *Doctrine of the Mean* together with the vernacular Korean *Eonhae* (consulted through a modern facsimile, *Daehak·Jungyong Bueonhae*, that combines the two) to design, implement, and formulate an empirical validation framework for a digital self-cultivation educational program (*Seongri-Education*).

Through close textual analysis of King Yeongjo’s 1758 Royal Preface (*Yeongjo Daewang Eoje*), Zhu Xi’s *Daxue Zhangju* and *Zhongyong Zhangju*, and the Joseon vernacular *Eonhae*, we demonstrate that King Yeongjo’s critique of textual alienation—*“the book remains the book, and I remain myself”* (*seojaseo ajaja*)—directly mirrors modern challenges in moral education. Synthesizing the complementary structure (*pyori*) of *Daxue*’s Three Guiding Principles and Eight Steps with *Zhongyong*’s Mind of Desire vs. Moral Mind (*insim–dosim*), Equilibrium and Harmony (*junghwa*), and Fivefold Method of Learning (*bakhak, simmun, sinsa, myeongbyeon, dokhaeng*), we establish a six-stage cyclical pedagogy: **Ipji (Aspiration), Geogyeong (Reverent Mindfulness), Gungri (Principled Inquiry), Yeokhaeng (Moral Action), Seongchal (Conscientious Reflection), and Susin (Lifelong Cultivation)**. We translate this framework into an open-source web and CLI software platform featuring parallel classical-modern reading, guided mindfulness timers, structured ethical inquiry worksheets, daily *sindok* (vigilance in solitude) journaling, and a six-competency radar dashboard. Finally, we specify a six-week quasi-experimental mixed-methods validation design integrating a 30-item Seongri Cultivation Competency Scale (SCCS-30), moral judgment assessment, self-control scales, and an automated Python statistical evaluation pipeline.

**Keywords**: Neo-Confucianism, *Daxue*, *Zhongyong*, Digital Self-Cultivation, Character Education, Moral Judgment, Self-Control, Educational Technology

---

## I. 서론

### 1. 연구의 배경 및 필요성

현대 디지털 문명은 지식 접근성과 정보 처리 속도를 비약적으로 확장하였으나, 동시에 주의력의 파편화, 즉각적 쾌락 추구에 따른 자기통제력 약화, 온라인 공간에서의 익명성과 도덕적 해이, 그리고 공동체적 공감 능력의 저하라는 심각한 인성적 위기를 초래하였다(Twenge, 2017; Baumeister & Tierney, 2011). 특히 생성형 인공지능과 추천 알고리즘이 인간의 인지적 판단과 의사결정을 대신하는 시대에 접어들수록, 인간 고유의 **도덕적 판단력(Moral Judgment)**과 **내면적 자기통제력(Self-Control)**, 그리고 삶의 목적을 스스로 정립하는 주체적 인격 형성 교육의 중요성은 그 어느 때보다 절실해지고 있다.

그러나 현행 학교 및 성인 대상 인성교육은 두 가지 구조적 한계를 노정한다. 첫째, 덕목을 추상적 지식으로 전달하거나 일회성 캠페인에 그쳐 일상적 행동 변화로 이어지지 못하는 **지행괴리(Knowing-Doing Gap)** 문제이다. 둘째, 인성교육을 정서적 위로(힐링)에만 국한하거나 반대로 외적 규율 준수에만 치우쳐, 인지적 탐구(이치의 이해)와 정서적 안정(마음의 다스림), 윤리적 실천(사회적 책임)을 통합하는 철학적·교육공학적 프레임워크가 부재하다.

이 지점에서 조선시대 500여 년간 인격 형성과 사회 윤리의 핵심 교육과정으로 기능해 온 **성리학(性理學)**, 특히 사서(四書) 중에서도 학문의 체제와 심성의 원리를 집약한 **《대학(大學)》**과 **《중용(中庸)》**의 수양론은 현대 인성교육의 본질적 대안을 제시한다. 조선 순조 20년(1820) 규장각에서 간행한 **경진신간 내각장판(庚辰新刊 內閣藏板)** 《대학장구대전》·《중용장구대전》과, 같은 해 같은 곳에서 별책으로 간행한 《대학언해》·《중용언해》는 관에서 정본과 한글 풀이를 함께 보급한 경전 교육 텍스트였다. 본 연구는 이 둘을 한 책으로 엮은 현대 영인본 《대학·중용 부언해》(학민문화사, 2022)를 대조 저본으로 삼는다.

### 2. 연구 목적 및 연구 문제

본 연구는 경진신간 내각장판 《대학·중용 부언해》의 원전 번역과 교육철학적 분석을 기반으로, 현대인이 일상에서 자기주도적으로 성리학적 인격 수양을 실천할 수 있는 디지털 교육 프로그램을 설계·구현하고 그 효과를 실증 검증하기 위한 연구 모형을 구축하는 것을 목적으로 한다. 이를 위해 다음과 같은 네 가지 연구 문제를 설정하였다.

1. **연구문제 1**: 성리학의 인간관과 경진신간 내각장판 《대학·중용 부언해》의 수양 사상은 현대의 도덕적 판단력 및 자기통제력 이론과 어떻게 접맥되는가?
2. **연구문제 2**: 《대학》과 《중용》의 표리(表裏) 통합 원리를 현대 교육과정으로 재구성할 때, 어떠한 단계별 수양 교육 모델과 교재 체계가 도출되는가?
3. **연구문제 3**: 도출된 6단계 수양 모델(입지·거경·궁리·역행·성찰·수신)을 디지털 교육 프로그램으로 구현하기 위한 핵심 아키텍처와 상호작용 기능은 무엇인가?
4. **연구문제 4**: 구현된 디지털 수양 교육 프로그램이 학습자의 도덕적 판단력과 자기통제력, 수양 역량에 미치는 효과를 과학적으로 검증하기 위한 연구 설계 및 분석 절차는 어떠한가?

---

## II. 이론적 배경: 성리학의 인간관과 교육철학

### 1. 성리학의 인간관: 본연지성(本然之性)과 기질지성(氣質之性)

성리학은 인간을 단순한 욕구 충족적 유기체나 수동적 환경 산물로 보지 않는다. 《중용》 제1장의 **“천명지위성(天命之謂性)”**에 대해 주희는 “성(性)은 곧 리(理)이다”라고 천명하며, 모든 인간이 태어날 때부터 인(仁)·의(義)·예(禮)·지(智)의 보편적 도덕 원리인 **본연지성(本然之性)**과, 온갖 이치를 갖추고 만사에 응하는 **명덕(明德: 虛靈不昧)**을 평등하게 부여받았다고 본다(《대학장구》 경1장; 《대학장구서》).

그럼에도 현실의 인간에게 도덕적 불완전성과 개인차가 발생하는 이유는 형체와 기질의 품부인 **기질지성(氣質之性)**이 청탁(淸濁)·수박(粹駁)에 따라 고르지 못하기 때문이다. 따라서 성리학에서 교육(修道之謂教)이란 외부의 규범을 강압적으로 주입하는 행위가 아니라, 기질의 치우침과 사사로운 욕망(人欲之私)을 교정하여 학습자 내면에 본래 깃든 밝은 덕(明德)과 도심(道心)을 스스로 회복하도록 돕는 **‘복성(復性)’의 과정**이다.

### 2. 인심(人心)·도심(道心)설과 현대 자기통제력 이론의 수렴

주희가 《중용장구서》에서 정식화한 16자 심전(**人心惟危, 道心惟微, 惟精惟一, 允執厥中**)은 현대 인지심리학 및 자기조절(Self-Regulation) 연구의 개념과 견주어 읽을 수 있다. 다음 표는 교육 설계를 위해 연구자가 제안하는 해석적 비교이며, 두 체계가 같은 대상을 가리킨다거나 심리학 연구가 성리학의 심성론을 입증한다는 뜻은 아니다. 특히 인심·도심은 지각의 도덕적 근원에 따른 구분이고, 시스템 1·2는 처리 방식에 따른 구분이라는 점에서 다르다.

| 성리학 개념 (《중용장구서》) | 성리학적 정의 | 현대 심리학·교육학 대응 개념 |
|---|---|---|
| **인심(人心)** | 형기의 사사로움(形氣之私)에서 비롯된 생리적·충동적 욕구 지각. 방치하면 위태로움(惟危) | 시스템 1(System 1) 자동적·충동적 처리, 즉각적 보상 지향 욕구(Kahneman, 2011) |
| **도심(道心)** | 성명의 바름(性命之正)에서 비롯된 도덕적 양심과 보편 원리 지각. 은미하여 놓치기 쉬움(惟微) | 시스템 2(System 2) 숙고적 실행기능, 내재화된 도덕 정체성(Aquino & Reed, 2002) |
| **유정(惟精)** | 인심과 도심의 경계를 명철하게 살펴 뒤섞이지 않게 분별함 | 메타인지적 자기모니터링, 인지적 재평가, 비판적 윤리 추론 |
| **유일(惟一)** | 본심의 바름을 굳게 지켜 잠시도 떠나지 않음 | 목표 유지력, 실행 의도(Gollwitzer, 1999), 자기통제력(Tangney et al., 2004) |
| **윤집궐중(允執厥中)** | 도심이 주인이 되고 인심이 명을 들어 지나침과 모자람이 없는 조화를 이룸 | 정서-인지 통합적 도덕 판단, 상황 적합적 실천 지혜(Phronesis) |

특히 주목할 점은 성리학이 인심을 제거 대상인 절대악으로 보지 않고, **“도심이 늘 한 몸의 주인이 되고 인심이 그 명령을 듣게 하는(道心常為一身之主, 人心每聽命焉)”** 통합적 조화를 지향한다는 점이다. 이는 억압보다 가치 내면화와 정서 조절을 결합하는 수양 전략을 시사한다. 자기통제를 쓰면 이후의 자기통제가 약해진다는 자아 고갈(Ego Depletion) 가설(Baumeister et al., 2007)이 관련 이론으로 자주 거론되지만, 36개 연구실이 참여한 사전등록 재현 연구에서는 효과가 매우 작고 유의하지 않았으므로($d = 0.06$; Vohs et al., 2021) 본 연구는 이를 근거로 삼지 않는다.

### 3. 《대학》과 《중용》의 교육철학적 표리(表裏) 구조

《독대학법》에서 주희는 **“《대학》은 학문의 처음과 끝을 두루 말한 책이요, 《중용》은 근본 원리와 지극한 경지를 가리킨 책”**이라 규정하였다.
- **《대학》의 교육 구조**: 명명덕·신민·지어지선의 **삼강령(목표)**과 격물·치지·성의·정심·수신·제가·치국·평천하의 **팔조목(단계)**을 통해 내면의 인지·정의적 수양(格致誠正修)을 공동체적 실천(齊治平)으로 확장하는 **수기치인(修己治人)**의 외적 뼈대(間架)를 제시한다.
- **《중용》의 교육 구조**: 미발(未發)의 **계신공구(居敬)**와 이발(已發)의 **신독(省察)**을 통해 중화(中和)를 이루고, 제20장의 **위학오목(博學·審問·愼思·明辨·篤行)**과 제27장의 **존덕성·도문학(尊德性·道問學)**을 통해 지성과 덕성을 함께 기르는 내적 심화 원리를 제시한다.

---

## III. 원전 분석과 현대적 재해석: 경진신간 내각장판 《대학·중용 부언해》

### 1. 영조대왕 어제(1758)의 교육학적 문제의식: ‘서자서 아자아(書自書, 我自我)’

본 연구가 대조 저본으로 삼은 경진신간 내각장판(1820) 계통의 영인본 《대학·중용 부언해》 권두에는 영조 34년(1758) 영조 임금이 65세에 친히 지은 〈영조대왕 어제〉 7면이 수록되어 있다. 영조는 19세, 29세, 63세, 그리고 65세에 이르기까지 평생 《대학》과 《중용》을 반복 강독하며 느낀 가장 깊은 탄식을 다음과 같이 토로한다.

> “이 책은 《중용》과 서로 표리를 이루어 차례와 조리가 이토록 명료한데도, 배우는 자들이 오히려 **책은 책대로 있고 나는 나대로 있으니(書自書, 我自我)** 어찌 탄식을 이길 수 있겠는가! 아, 명덕은 어디에 있는가? 곧 나의 한마음에 있다.” (〈영조대왕 어제〉, 원본 p.2–3)

이 진단은 현대 디지털 인성교육이 반드시 해결해야 할 핵심 과제를 정조준한다. 고전 원문을 단순히 전자책이나 동영상 강의로 제공하는 것만으로는 ‘서자서 아자아’를 벗어날 수 없다. 학습자가 **원전의 구절을 자신의 오늘 하루 감정·갈등·선택과 직접 대조하고 성찰하며 반복 실천(輪回以講·溫故知新)**하도록 설계된 상호작용적 학습 루프가 필수적이다.

### 2. 조선 언해(諺解)의 보편 교육 정신과 현대 디지털 접근성

1820년 내각은 한문 대전본과 함께 언해본을 간행하였다. 규장각 책판 목록에는 1820년 내각판 《중용장구대전》과 《중용언해》가 별개의 책으로 올라 있다. 본 연구가 저본으로 삼은 현대 영인본은 이 언해(예: “大學의 道는 明德을 밝힘에 있으며…”, “하늘이 명하신 것을 성이라 이르고…”)를 한문 원문과 주석의 상단 난외에 붙여 엮은 것으로, 난외 병기 자체는 1820년 판본의 특징이 아니라 영인본의 편집으로 보인다(1820년 원본 실물은 확인하지 못하였다). 그럼에도 언해본의 관찬 간행은 경전의 뜻을 한글로 풀어 독자를 넓히려 한 노력으로 읽을 수 있으며, 이는 **교화(化民成俗)**의 이념과 통한다. 본 프로젝트는 이 전통을 계승하여, 한문 원문—조선 언해—현대 한국어 번역—성리학 주석을 한 화면에서 병렬 대조할 수 있는 디지털 원전 학습관으로 재해석하였다.

### 3. 도덕적 판단력과 자기통제력 함양을 위한 6단계 수양 모델 도출

원전 분석 결과를 바탕으로, 《대학》의 팔조목과 《중용》의 위학오목·성(誠)·중화론을 현대 학습자가 1일·1주·6주 단위로 순환 실천할 수 있는 **6단계 성리학적 인간 형성 모델**로 통합 재구성하였다.

```
[1. 입지(立志)] ──▶ [2. 거경(居敬)] ──▶ [3. 궁리(窮理)]
   가치·목표 정립        집중·정서 안정        비판적 이치 탐구
        ▲                                          │
        │                                          ▼
[6. 수신(修身)] ◀── [5. 성찰(省察)] ◀── [4. 역행(力行)]
   인격 통합·확장        신독·자기 교정        윤리적 일상 실천
```

| 단계 | 원전 핵심 근거 | 함양 핵심 역량 | 현대 심리·교육 메커니즘 |
|---|---|---|---|
| **1. 입지(立志)** | 《대학》 명명덕·지선 / 《중용》 천명지위성 / 어제 “순하인 여하인” | 도덕적 정체성, 삶의 목적 | 목표 설정(Goal Setting), 내재적 가치 명료화 |
| **2. 거경(居敬)** | 《대학》 정심·지정정안려득 / 《중용》 계신공구·미발지중 | 자기통제력, 주의 집중, 정서 조절 | 마음챙김(Mindfulness), 호흡·정좌 기반 주의 안정 |
| **3. 궁리(窮理)** | 《대학》 격물치지 보망장 / 《중용》 박학·심문·신사·명변·집양용중 | 도덕적 판단력, 비판적 사고 | 윤리적 딜레마 숙의, 다관점 추론, 인지 편향 교정 |
| **4. 역행(力行)** | 《대학》 성의·혈구지도 / 《중용》 독행·충서·오달도 | 윤리적 실천력, 공감적 행동 | 실행 의도(If-Then 계획), 습관 형성 루프 |
| **5. 성찰(省察)** | 《대학》 신독·자겸·일신 / 《중용》 반구저기·내성불구 | 메타인지, 자기교정, 도덕적 정직성 | 구조화 성찰 일지, 피드백 기반 행동 수정 |
| **6. 수신(修身)** | 《대학》 수신제가치국평천하 / 《중용》 지성무식·성기성물 | 전인적 인격 통합, 공동체 시민성 | 장기 역량 추적, 사회적 관계 확장 및 봉사 실천 |

---

## IV. 디지털 수양 교육 프로그램(`Seongri-Education`)의 설계와 구현

### 1. 교육공학적 설계 원리

본 프로그램은 단순한 지식 전달형 LMS가 아니라 **‘자기주도형 수양 코칭 시스템(Self-Directed Cultivation Coaching System)’**으로 설계되었으며, 다음 다섯 가지 설계 원리를 따른다.

1. **원전-실천 직결 원리(Text-to-Practice Coupling)**: 모든 수양 활동(타이머, 윤리 탐구, 성찰록)은 《대학》·《중용》의 구체적 원문·언해·번역 구절과 연결되어 ‘서자서 아자아’를 차단한다.
2. **인지-정의-행동 통합 원리**: 읽기(인지), 정좌·호흡(정의/주의), 윤리 분석(판단), 일상 실천 체크(행동), 신독 성찰(메타인지)을 단일 학습 세션 안에 순환 배치한다.
3. **비경쟁·내재적 동기 원리(자겸·自慊)**: 외적 순위표나 과도한 게임화(Gamification)가 초래할 수 있는 위선적 과시(的然而日亡)를 배제하고, 어제의 나와 오늘의 나를 비교하는 내면적 성찰 시각화(闇然而日章)를 채택한다.
4. **프라이버시 우선 로컬 영속성 원리(신독·愼獨)**: 학습자의 내밀한 신독 성찰 기록은 외부 서버에 강제 전송하지 않고 사용자 기기(LocalStorage / SQLite·JSON)에 안전하게 저장하며, 원할 때만 내보내어 연구·회고에 활용할 수 있게 한다.
5. **오픈소스 재현성과 경량성**: 외부 클라우드 의존성이나 복잡한 빌드 없이 표준 웹 브라우저와 파이썬 표준 라이브러리만으로 즉시 실행 가능하도록 구현하여 학교·대학·지역사회 어디서나 배포할 수 있게 한다.

### 2. 시스템 아키텍처 및 주요 모듈

`Seongri-Education` 애플리케이션은 **프론트엔드 웹 수양관(`application/web/`)**과 **터미널 CLI 수양 코치(`application/seongri_cli/`)**의 이중 인터페이스로 구현되었다.

1. **원전 대조 학습관 (Classic Parallel Reader)**:
   - 영조대왕 어제, 《대학》 경1장·전10장, 《중용》 핵심 33장 전체의 한문 원문, 조선 언해, 현대 한국어 번역, 수양 주석을 단계별·키워드별로 즉시 검색 및 병렬 열람.
2. **6단계 수양 여정 모듈 (6-Stage Curriculum Engine)**:
   - 입지→거경→궁리→역행→성찰→수신의 각 단계별 핵심 강의, 원전 독해, 확인 문답(Self-Check Quiz), 일상 실천 과제를 단계적으로 완료하고 진도를 저장.
3. **거경(居敬) 정좌·호흡 수련기 (Geogyeong Mindfulness Timer)**:
   - 3분·5분·10분·15분 맞춤형 정좌 타이머와 호흡 리듬 가이드(4초 들숨–4초 머묾–6초 날숨), 수련 전후 마음 상태(분치·공구·호락·우환의 치우침 여부) 자가 기록.
4. **궁리(窮理) 5단계 윤리 탐구 워크시트 (Gungri Inquiry Lab)**:
   - 《중용》 제20장의 **박학(상황 사실 파악) → 심문(이해관계자 질문) → 신사(혈구지도·시중 적용) → 명변(의리와 사욕 분별) → 독행(구체적 실천 계획)**의 5단계 프레임워크로 일상적 도덕 딜레마를 구조화하여 분석·저장.
5. **신독(愼獨) 일일 성찰록 (Daily Seongchal Journal)**:
   - 매일 저녁 6대 수양 영역(입지·거경·궁리·역행·성찰·수신)을 1~5점 리커트 척도로 자가 점검하고, 오늘의 ‘잘 실천한 점(自慊)’과 ‘내일 교정할 점(日新)’을 기록.
6. **6대 수양 역량 레이더 차트 및 대시보드 (Competency Dashboard)**:
   - SVG 기반 실시간 6각형 레이더 차트와 누적 성찰 기록, 연속 수양 일수(지성무식 지표), JSON 백업/복원 기능 제공.
7. **Python CLI 수양 코치 (`seongri_app.py`)**:
   - 명령줄 환경에서 오늘의 경전 1구절 열람(`quote`), 6단계 과정 조회(`curriculum`), 5단계 궁리 기록(`inquire`), 신독 성찰 기록(`reflect`), 성리학 30문항 역량 자가진단(`assess`), 누적 성장 리포트 출력(`report`)을 지원.

---

## V. 교육 효과 검증을 위한 연구 설계

### 1. 연구 설계 (Research Design)

본 디지털 수양 교육 프로그램의 실증적 효과를 검증하기 위하여 **비동등 통제집단 사전-사후-추후 준실험 설계(Non-equivalent Control Group Pretest–Posttest–Follow-up Quasi-Experimental Design)**에 질적 성찰 일지 내용 분석을 결합한 **설명적 순차 혼합연구(Explanatory Sequential Mixed-Methods Design)**를 채택한다.

- **연구 대상**: 대학생 및 일반 성인 학습자 총 $N = 144$명 모집 (실험집단 $n = 72$, 대기통제집단 $n = 72$). 독립표본 양측 $t$-검정에서 검정력 $1-\beta = 0.80$, 유의수준 $\alpha = 0.05$, 중간 효과크기 $d = 0.50$을 충족하려면 분석 시점에 집단당 64명(총 128명)이 필요하며, 여기에 탈락률 10%를 가정하였다.
- **처치 기간 및 절차**:
  - **사전 검사($T_0$, 0주차)**: 모든 참여자 대상 SCCS-30, 도덕적 판단력 검사, 자기통제력 척도, 마음챙김 척도 실시.
  - **교육 처치(1–6주차, 총 42일)**: 실험집단은 주당 1단계씩 6단계 교육과정과 매일 15분 내외의 `Seongri-Education` 디지털 수양 루프(원전 1절 읽기 + 거경 정좌 + 주 2회 궁리 워크시트 + 매일 저녁 신독 성찰록)를 수행. 통제집단은 동일 기간 일반 교양 독서 활동 수행(사후 검사 후 프로그램 개방).
  - **사후 검사($T_1$, 6주차 직후)** 및 **추후 유지 검사($T_2$, 10주차, 종료 4주 후)**: 효과의 즉각적 발현과 행동 지속성(지성무식 효과) 검증.

### 2. 측정 도구 (Measurement Instruments)

| 측정 변인 | 측정 도구 | 문항 수 / 척도 | 신뢰도 기준 |
|---|---|---|---|
| **성리학적 수양 역량** | 자체 개발 **SCCS-30** (입지·거경·궁리·역행·성찰·수신 6개 하위요인 × 5문항) | 30문항 / 5점 리커트 | Cronbach's $\alpha \ge .80$ |
| **도덕적 판단력** | 한국판 도덕적 판단력 검사(K-DIT / P-index) + 6대 현대 윤리 딜레마 루브릭 | 6개 시나리오 / 0–100점 | 평가자간 일치도 $\kappa \ge .75$ |
| **자기통제력** | 한국판 간이 자기통제력 척도(Brief Self-Control Scale, Tangney et al., 2004) | 13문항 / 5점 리커트 | Cronbach's $\alpha \ge .80$ |
| **주의 집중 및 거경** | 마음챙김 주의자각 척도(MAAS, Brown & Ryan, 2003) | 15문항 / 6점 리커트 | Cronbach's $\alpha \ge .82$ |
| **실천 및 성찰 로그** | 프로그램 내 정좌 누적 시간, 성찰 일지 작성률, 질적 성찰 텍스트 | 행동 로그 + 질적 코딩 | 질적 삼각검증(Triangulation) |

### 3. 통계 분석 방법 및 파일럿 검증 파이프라인

수집된 정량 데이터는 본 저장소의 [`research/evaluation_analysis.py`](../research/evaluation_analysis.py) 파이프라인을 통해 다음 절차로 검증한다.
1. **신뢰도 및 동질성 검증**: 하위요인별 Cronbach's $\alpha$ 산출 및 사전 점수($T_0$)에 대한 실험·통제집단 독립표본 $t$-검정.
2. **집단 내 변화량 검증**: 대응표본 $t$-검정(Paired $t$-test) 및 효과크기(Cohen's $d$).
3. **순처치 효과 추정**: 이중차분법(Difference-in-Differences, DID) 및 사전 점수를 공변량으로 통제한 공분산분석(ANCOVA / OLS 회귀보정: $Y_{\text{post}} = \beta_0 + \beta_1 \text{Group} + \beta_2 Y_{\text{pre}} + \epsilon$).
4. **합성 파일럿 데이터 검증**: 실제 연구 착수 전 통계 파이프라인의 타당성과 검정력을 점검하기 위해 60명 규모(실험 30, 통제 30)의 합성 파일럿 데이터셋(`research/pilot_synthetic_data.csv`)을 생성·검증하였으며, 이를 통해 사전-사후-집단간 비교 리포트가 재현 가능하게 산출됨을 확인하였다.

---

## VI. 논의 및 결론

본 연구는 경진신간 내각장판 《대학·중용 부언해》의 원전 번역과 철학적 분석에서 출발하여, 현대인이 일상 속에서 성리학적 인간 형성을 실천할 수 있는 6단계 교육과정, 오픈소스 디지털 수양 교육 프로그램(`Seongri-Education`), 그리고 과학적 효과 검증 연구 설계를 하나의 유기적 체계로 완성하였다.

본 연구가 지니는 학술적·실천적 의의는 세 가지로 요약된다.
첫째, **원전의 현대적 복원과 실천적 전환**이다. 영조대왕 어제와 조선 언해본에 담긴 ‘서자서 아자아 극복’ 및 ‘보편적 교화’ 정신을 현대의 웹·CLI 학습 환경으로 계승함으로써, 고전을 박제된 문헌이 아닌 살아있는 일상의 수양 도구로 전환하였다.
둘째, **동양 수양 철학과 현대 심리·교육공학의 통합**이다. 성리학의 인심·도심, 거경·궁리, 신독·성찰 개념을 자기통제력, 마음챙김, 비판적 윤리 추론, 메타인지 성찰의 현대 과학 언어와 정밀하게 연결하여 실증 연구가 가능한 조작적 정의와 척도(SCCS-30)를 제시하였다.
셋째, **개방형 연구·교육 생태계(Open Education & Open Science) 구축**이다. 원전 번역, 논문, 6단계 교재, 실행 가능한 소프트웨어, 검증 분석 코드를 GitHub에 전면 공개함으로써 후속 연구자·교육자·학습자가 자유롭게 수정·확장하고 실제 학교·기업·시민 교육 현장에서 실증 데이터를 축적할 수 있는 토대를 마련하였다.

향후 연구에서는 본 연구 설계에 따라 실제 대학 및 성인 평생교육 현장에서 6주 준실험을 수행하여 SCCS-30의 구인타당도(확인적 요인분석, CFA)와 장기 추적 유지 효과를 실증하고, 윤리적 안전장치를 갖춘 소크라테스식 AI 문답(審問) 보조 기능을 결합하여 맞춤형 성리학 수양 학습 환경을 더욱 고도화할 필요가 있다.

---

## 참고문헌

### 1. 원전 자료
- 서울대학교 규장각한국학연구원. 「규장각 소장 책판의 현황과 가치」. https://kyudb.snu.ac.kr/brd/viewBrd.do?siteCd=DBSP&menuId=10021&postSeq=10520&listChk=tree&mid=HEJ&book_cate=HEJ22&focus=d11sd113
- 《大學·中庸 附諺解》 (庚辰新刊 內閣藏板 1820 계통, 학민문화사 영인본, 2022). 영조대왕 어제(1758), 주희 《大學章句》·《中庸章句》(1189), 명 호광 등 편 《四書大全》(1415), 조선 선조 명찬 《四書諺解》(1590) 수록.
- 주희(朱熹) 저, 성백효 역주 (2015). 《대학·중용집주》. 전통문화연구회.
- 이황(李滉) 저 (1568). 《성학십도(聖學十圖)》.
- 이이(李珥) 저 (1577). 《격몽요결(擊蒙要訣)》.

### 2. 국내외 학술 문헌
- Aquino, K., & Reed, A. (2002). The self-importance of moral identity. *Journal of Personality and Social Psychology*, 83(6), 1423–1440.
- Baumeister, R. F., Vohs, K. D., & Tice, D. M. (2007). The strength model of self-control. *Current Directions in Psychological Science*, 16(6), 351–355.
- Baumeister, R. F., & Tierney, J. (2011). *Willpower: Rediscovering the Greatest Human Strength*. Penguin Press.
- Brown, K. W., & Ryan, R. M. (2003). The benefits of being present: Mindfulness and its role in psychological well-being. *Journal of Personality and Social Psychology*, 84(4), 822–848.
- Gollwitzer, P. M. (1999). Implementation intentions: Strong effects of simple plans. *American Psychologist*, 54(7), 493–503.
- Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux.
- Kohlberg, L. (1981). *The Philosophy of Moral Development*. Harper & Row.
- Rest, J. R., Narvaez, D., Thoma, S. J., & Bebeau, M. J. (1999). DIT2: Devising and testing a revised instrument of moral judgment. *Journal of Educational Psychology*, 91(4), 644–659.
- Tangney, J. P., Baumeister, R. F., & Boone, A. L. (2004). High self-control predicts good adjustment, less pathology, better grades, and interpersonal success. *Journal of Personality*, 72(2), 271–324.
- Vohs, K. D., Schmeichel, B. J., Lohmann, S., et al. (2021). A multisite preregistered paradigmatic test of the ego-depletion effect. *Psychological Science*, 32(10), 1566–1581. https://doi.org/10.1177/0956797621989733
- Twenge, J. M. (2017). *iGen: Why Today's Super-Connected Kids Are Growing Up Less Rebellious, More Tolerant, Less Happy*. Atria Books.
- 금장태 (2003). 《조선조 유학사상 연구》. 서울대학교출판부.
- 문용린 (2004). 《도덕성 발달 이론과 교육》. 학지사.
- 이승환 (2012). 《유가사상의 사회철학적 재조명》. 고려대학교출판부.
- 한형조 (2008). 《주희에서 정약용으로: 조선유학의 철학적 패러다임 연구》. 세계사.
