<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/banner_mobile_dark.svg">
  <source media="(max-width: 600px)" srcset="docs/images/banner_mobile_light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner_wide_dark.svg">
  <img src="docs/images/banner_wide_light.svg" width="100%" alt="환승역애: 서울 지하철 광고 타겟팅">
</picture>

# 환승역애: 서울 지하철 광고 타겟팅

**[대시보드 보기 (Tableau)](https://public.tableau.com/app/profile/.40993409/viz/230_17978307323250/1)**

| | |
|---|---|
| **문제** | 유동인구가 많은 역만 고르면, 광고할 대상이 언제 어느 역에 있는지는 알기 어려움 |
| **본인 역할** | 5인 팀에서 승하차 데이터 수집·전처리, 시간대별 군집화, 군집 레이블 통합(공동) 담당 |
| **핵심 결과** | **230개 역을 4자리 프로파일로 유형화, 광고 후보 93개 역 분류** |

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/kpi_mobile_dark.svg">
  <source media="(max-width: 600px)" srcset="docs/images/kpi_mobile_light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/kpi_wide_dark.svg">
  <img src="docs/images/kpi_wide_light.svg" width="100%" alt="핵심 결과. 4자리 프로파일로 유형화: 230개 역 (서울 1~8호선, 2025년 평일 하차). 광고 후보 역 분류: 93개 역 (1군 45, 2군 17, 3군 31). 하루를 나눈 시간대: 4개 (승하차 규모와 하차 비율 기준)">
</picture>

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/station_tiers_mobile_dark.svg">
  <source media="(max-width: 600px)" srcset="docs/images/station_tiers_mobile_light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/station_tiers_wide_dark.svg">
  <img src="docs/images/station_tiers_wide_light.svg" width="100%" alt="역 분류 지도: 1군 45개, 2군 17개, 3군 31개, 그 외 137개 역">
</picture>

## 문제 정의
- 같은 역도 아침에는 출근지, 저녁에는 주거지처럼 시간대마다 성격이 다름
- 목표: 시간대별 특성을 합쳐 역의 하루 유형을 만들고, 타겟에 맞는 역과 대체 역을 추천

## 데이터와 분석 과정
**데이터:** 2025년 서울 1~8호선 역별·시간대별 승하차 인원(공공데이터포털), 역세권 종사자·점포·인구 데이터

1. 역명 표기를 통일하고 평일 하차 인원 집계 (230개 역)
2. 승하차 규모와 하차 비율로 하루를 4개 시간대로 구분
3. 시간대별 하차 인원 상위 50% 역 추출
4. 출근지, 낮 상권, 주거지, 밤 상권 군집을 4자리 프로파일로 통합 (예: 사당역 1030)
5. 프로파일과 하차 인원으로 1·2·3군 분류

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/alighting_by_hour_mobile_dark.svg">
  <source media="(max-width: 600px)" srcset="docs/images/alighting_by_hour_mobile_light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/alighting_by_hour_wide_dark.svg">
  <img src="docs/images/alighting_by_hour_wide_light.svg" width="100%" alt="시간대별 하차 비중: 9시 이전 21.2%, 9~17시 40.4%, 17~20시 24.4%, 20시 이후 14.0%">
</picture>

## 주요 결과

| 분류 | 역 수 | 기준 |
|---|---:|---|
| 1군 | 45 | 4개 시간대 모두 상위 50%, 같은 프로파일 중 하차 인원 1위 |
| 2군 | 17 | 4개 시간대 모두 상위 50%, 1군과 같은 프로파일 |
| 3군 | 31 | 3개 시간대 상위 50%, 프로파일 4자리 중 3자리 이상 일치 |

### 4자리 프로파일 읽는 법
앞에서부터 하루의 순서대로 읽습니다. 예: 강남역 **3030**

| 자리 | 시간대 | 의미 | 강남역 |
|---|---|---|---|
| 첫째 | 9시 이전 | 출근지: 비중이 가장 큰 업종 | 3 전문 과학 및 기술 서비스업 |
| 둘째 | 9~17시 | 낮 상권: 비중이 가장 큰 점포 | 0 일반음식점 |
| 셋째 | 17~20시 | 주거지: 연령대와 가구 구성 | 3 서울 스탠다드 시티 |
| 넷째 | 20시 이후 | 밤 상권: 비중이 가장 큰 점포 | 0 일반음식점 |

번호는 결과 파일 기준입니다. 팀 보고서 6장부터는 후보 역이 없는 출근지 군집 4(운수 및 창고업)를 빼고 번호를 당겨, 결과 파일의 첫째 자리 5~9가 4~8로 적혀 있습니다.

### 대체 역 추천 예시
강남역 집행이 어려울 때 프로파일이 비슷한 역을 찾는 예시입니다.

| 분류 | 역 | 프로파일 | 상위 50% 시간대 | 강남역 대비 하차 인원 |
|---|---|---|---:|---:|
| 1군 | 강남 | 3030 | 4개 | 100% |
| 2군 | 발산 | 3030 | 4개 | 30.0% |
| 3군 | 목동 | **0**030 | 3개 | 22.7% |
| 3군 | 마포 | **5**030 | 3개 | 19.1% |
| 3군 | 한성대입구 | **2**030 | 3개 | 17.5% |

3군은 해당하는 9개 역 중 3개만 표시했으며, 굵은 글씨는 강남역과 다른 자리입니다. 프로파일이 비슷하다는 뜻이고, 광고 효과가 같다는 뜻은 아닙니다.

## 담당 역할

| 본인 | 공동 | 팀원 |
|---|---|---|
| 승하차 데이터 수집, 역명 전처리 | 군집 레이블 통합, 종합 프로파일 도출 | 출근지 군집화 |
| 시간대별 군집화, 상위 역 추출 | | 낮·밤 상권 군집화 |
| 종합 프로파일 세부 시각화, 보고서 작성 | | 주거지 군집화 |

팀원이 만든 군집화 코드는 포함하지 않았고, 통합 단계에서 그 결과 파일을 입력으로 사용합니다.

## 검증과 한계
### CPM 비교: 추천 타당성을 입증하지 못함
1군 장지역의 CPM(노출 1,000회당 광고비)을 단가를 확인한 나머지 12개 역과 비교했습니다. 하차 인원을 노출로 가정했고, 단가와 금액은 비공개라 순위와 비율만 표기합니다.

| 노출 기준 | CPM 순위 (낮은 순) | 12개 역 평균 대비 | 12개 역 중앙값 대비 |
|---|---:|---:|---:|
| 전체 승객, 하루 전체 | 5 / 13 | -1.4% | -3.8% |
| 전체 승객, 17~20시 | 2 / 13 | -37.5% | -41.7% |
| 우대권, 하루 전체 | 4 / 13 | -36.0% | -32.4% |
| 우대권, 17~20시 | 1 / 13 | -58.8% | -57.1% |

**노출 기준에 따라 순위가 1~5위로 달라져, 이 비교만으로는 추천이 타당하다고 입증하지 못했습니다.**

- **군집 불일치:** 보고서는 장지역을 "액티브 실버" 타겟의 대표 역으로 들었지만, 실제 주거지 군집은 "서울 스탠다드 시티"
- **우대권 시간대 분포:** 우대권 하차는 9~17시에 62.9%, 17~20시에 16.8%. 노인 타겟에 17~20시가 적합하다는 근거 부족
- **우대권의 범위:** 노인 외에 장애인, 국가유공자 등도 포함될 수 있음
- **단일 역 비교:** 장지역 하나를 본 결과이며, 하차 인원은 광고를 실제로 본 사람 수가 아님
- 보고서의 분모 오류와 평일 기준 결과: [CPM 정정 기록](docs/cpm_correction.md)

### 분석 범위와 군집의 한계
- **평일만 분석:** 주말, 공휴일, 계절에 따른 차이는 반영하지 못함
- **1위 업종만 쓴 군집화:** 출근지와 낮·밤 상권은 역마다 비중이 가장 큰 업종 하나만 남겨 군집화. 실루엣 점수(출근지 0.868, 낮 0.714, 밤 0.850)는 이 단순화 때문에 높게 나올 수 있어, 군집 품질의 근거로 보기 어려움

### 개선점
- 상위 여러 업종을 함께 반영해 군집이 유지되는지 확인
- 타겟별로 시간대를 먼저 정한 뒤 역을 비교
- 1·2·3군 여러 역의 단가를 확보해, 분류 순위와 광고 효율의 관계를 검증

### 실행 상태
- `notebooks/` 10개: 01부터 순서대로 실행 확인. 원본 데이터와 팀 군집 결과 파일이 있어야 함
- `src/recalculate_cpm.py`: 저장소의 가상 단가 예시로 실행 확인. 실제 결과는 재현되지 않음

## 폴더 구조와 기술 스택
```
├── data/        데이터 설명, 가상 단가 예시
├── docs/        CPM 정정 기록, 그림
├── notebooks/   01 시간대 군집화 → 02 시간대별 상위 역 → 03·04 통합 → 05 역 분류
└── src/         CPM 비교 스크립트
```
Python, pandas, scikit-learn, Matplotlib, Seaborn, Folium
