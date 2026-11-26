import pandas as pd

def 정제(df):
    """
    CSV 데이터를 정제하는 함수
    
    처리 규칙:
    1) 점수가 비어 있는 행은 삭제한다.
    2) 모든 열이 완전히 같은 행은 하나만 남긴다.
    3) 반과 과목의 앞뒤 공백을 제거한다.
    4) 점수가 0~100 밖인 행은 삭제한다.
    """
    
    # 원본 데이터 복사
    result = df.copy()
    print(f"초기 행 수: {len(result)}")
    
    # 1) 점수가 비어 있는 행 삭제
    result = result.dropna(subset=['점수'])
    print(f"1) 점수 결측치 제거 후: {len(result)}")
    
    # 2) 모든 열이 완전히 같은 행은 하나만 남긴다
    result = result.drop_duplicates()
    print(f"2) 완전 중복 제거 후: {len(result)}")
    
    # 3) 반과 과목의 앞뒤 공백 제거
    result['반'] = result['반'].str.strip()
    result['과목'] = result['과목'].str.strip()
    print(f"3) 반/과목 공백 제거 후: {len(result)}")
    
    # 4) 점수가 0~100 범위 밖인 행 삭제
    result = result[(result['점수'] >= 0) & (result['점수'] <= 100)]
    print(f"4) 점수 범위(0-100) 검증 후: {len(result)}")
    
    return result


import pandas as pd
df = pd.read_csv("scores_2026.csv")
df = 정제(df)
print(sorted(df["반"].unique()))      # ['1반', '2반']       ← 세 개에서 두 개로
print(sorted(df["과목"].unique()))    # ['수학','영어','프로그래밍'] ← 네 개에서 세 개로

df_math = df[df['과목'] == '수학']
print(len(df_math))

# '반'으로 묶어 점수 평균 내기
print("\n=== 반별 평균 점수 ===")
print(df.groupby('반')['점수'].mean())

# '과목'과 '반' 두 기준으로 묶기
print("\n=== 반-과목별 평균 점수 ===")
print(df.groupby(['과목', '반'])['점수'].mean())

# '반'으로 묶어 개수, 평균, 중앙값, 최댓값을 한 표로 나타내기
print("\n=== 반별 통계 (개수, 평균, 중앙값, 최댓값) ===")
print(df.groupby('반')['점수'].agg(
    개수='count',
    평균='mean',
    중앙값='median',
    최댓값='max'
).round(2))

