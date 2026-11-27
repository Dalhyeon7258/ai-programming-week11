# test_analysis.py
import pandas as pd
from analysis import 정제

폴더 = __file__[:-len("test_analysis.py")]
본  = 정제(pd.read_csv(폴더 + "scores_2026.csv"))
미니 = 정제(pd.read_csv(폴더 + "mini.csv"))
def test_정제하면_100행이_남는다():           # ① 행 수 보존
    assert len(본) == 100

def test_반은_두_종류만_남는다():             # ① 행 수 보존
    assert sorted(본["반"].unique()) == ["1반", "2반"]

def test_그룹합이_전체합과_같다():             # ② 합계 일치
    assert 본.groupby("반")["점수"].sum().sum() == 본["점수"].sum()

def test_손계산과_일치한다():                 # ③ 손계산 대조
    assert round(본.groupby("반")["점수"].mean()["1반"], 2) == 78.24

def test_정제_순서와_원본_보존(capsys):
    원본 = pd.DataFrame([
        ["001", "가", "1반", "수학", 0],
        ["001", "가", "1반", "수학", 0],
        ["001", "가", " 1반 ", " 수학 ", 0],
        ["002", "나", "2반", "영어", 100],
        ["003", "다", "1반", "수학", -1],
        ["004", "라", "1반", "영어", 101],
        ["005", "마", "2반", "영어", None],
    ], columns=["학번", "이름", "반", "과목", "점수"])
    원본_복사 = 원본.copy(deep=True)

    결과 = 정제(원본)

    pd.testing.assert_frame_equal(원본, 원본_복사)
    assert 결과["학번"].tolist() == ["001", "001", "002"]
    assert 결과["반"].tolist() == ["1반", "1반", "2반"]
    assert 결과["과목"].tolist() == ["수학", "수학", "영어"]
    assert 결과["점수"].tolist() == [0, 0, 100]
    assert capsys.readouterr().out.splitlines() == [
        "빈 점수 삭제 후: 6",
        "중복 삭제 후: 5",
        "공백 제거 후: 5",
        "점수 범위 확인 후: 3",
    ]
