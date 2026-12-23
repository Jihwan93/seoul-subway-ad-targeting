"""노출 기준(승객 유형 x 시간대)에 따른 역별 CPM 순위와 차이를 비교한다.

실제 광고 단가는 비공개이므로 가상의 역과 단가로 실행된다.
CPM = 광고 단가 / 하차 인원 * 1000
"""
import sys
from pathlib import Path

import pandas as pd

DEFAULT_INPUT = Path(__file__).resolve().parents[1] / "data" / "sample" / "cpm_example.csv"
BASES = {
    "전체 승객, 하루 전체": "all_day",
    "전체 승객, 17~20시": "all_17_20",
    "우대권, 하루 전체": "senior_day",
    "우대권, 17~20시": "senior_17_20",
}


def compare(df, target):
    """대상 역의 CPM 순위(낮은 순)와 나머지 역 평균, 중앙값 대비 차이(%)."""
    rows = []
    for label, column in BASES.items():
        cpm = df["ad_fee_example"] / df[column] * 1000
        others = cpm.drop(target)
        rows.append({
            "기준": label,
            "순위": f"{int(cpm.rank(method='min')[target])}/{len(cpm)}",
            "평균 대비(%)": round((cpm[target] / others.mean() - 1) * 100, 1),
            "중앙값 대비(%)": round((cpm[target] / others.median() - 1) * 100, 1),
        })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    data = pd.read_csv(DEFAULT_INPUT).set_index("station")
    station = sys.argv[1] if len(sys.argv) > 1 else data.index[0]
    print(f"[가상 데이터] 대상 역: {station}")
    print(compare(data, station).to_string(index=False))
